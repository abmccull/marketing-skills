#!/usr/bin/env python3
"""Validate marketing skill structure, frontmatter, and local links.

Usage:
  python3 _system/scripts/validate_skills.py
  python3 _system/scripts/validate_skills.py --root /path/to/repo

Exit codes:
  0  All required checks passed
  1  One or more required checks failed
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Iterable
from urllib.parse import unquote, urlparse

try:
    import yaml
except ImportError:  # pragma: no cover - CI installs PyYAML
    yaml = None


STABLE_SKILLS = (
    "start-here",
    "brand-voice",
    "positioning-angles",
    "direct-response-copy",
    "keyword-research",
    "seo-content",
    "email-sequences",
    "lead-magnet",
    "newsletter",
    "content-atomizer",
    "creative",
)

DRAFT_SKILLS = (
    "audience-research",
    "landing-page",
    "local-presence",
)

REQUIRED_SYSTEM_FILES = (
    "README.md",
    "ARCHITECTURE.md",
    "docs/IMPROVEMENTS.md",
    "_system/brand-memory.md",
    "_system/output-format.md",
    "_system/scripts/install.sh",
    "_system/scripts/doctor.sh",
    "_system/scripts/e2e-fresh-install.sh",
    "_system/scripts/package.sh",
    "_system/scripts/validate_skills.py",
    "_system/schemas/voice-profile.schema.json",
    "_system/schemas/campaign-brief.schema.json",
    "_system/schemas/keyword-plan.schema.json",
    "_system/schemas/email-sequence-summary.schema.json",
    "_system/schemas/ad-matrix.schema.json",
    "_system/schemas/content-brief.schema.json",
)

REQUIRED_SKILL_FILES = {
    "positioning-angles": (
        "references/angle-frameworks.md",
        "references/dunford-positioning.md",
        "references/hormozi-offer.md",
        "references/schwartz-sophistication.md",
        "references/unique-mechanism.md",
    ),
    "direct-response-copy": ("references/COPYWRITING_PLAYBOOK.md",),
    "seo-content": ("references/eeat-examples.md",),
    "lead-magnet": (
        "references/format-examples.md",
        "references/info-product-magnets.md",
        "references/psychology.md",
        "references/saas-magnets.md",
        "references/services-magnets.md",
    ),
    "newsletter": ("references/newsletter-examples.md",),
    "content-atomizer": ("references/platform-playbook.md",),
    "creative": (
        "references/MODEL_REGISTRY.md",
        "references/VISUAL_INTELLIGENCE.md",
        "modes/product-photo.md",
        "modes/product-video.md",
        "modes/social-graphics.md",
        "modes/talking-head.md",
        "modes/ad-creative.md",
    ),
}

FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
MD_LINK_RE = re.compile(r"(!?\[[^\]]*\]\()([^)]+)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
PLACEHOLDER_TARGETS = {
    "url",
    "URL",
    "PREVIEW_URL",
    "#",
}
SKIP_DIR_NAMES = {".git", ".github", "__pycache__", "node_modules"}


class Reporter:
    def __init__(self) -> None:
        self.failures: list[str] = []
        self.warnings: list[str] = []
        self.passes = 0

    def ok(self, message: str) -> None:
        self.passes += 1
        print(f"  PASS  {message}")

    def fail(self, message: str) -> None:
        self.failures.append(message)
        print(f"  FAIL  {message}")

    def warn(self, message: str) -> None:
        self.warnings.append(message)
        print(f"  WARN  {message}")


def github_slug(heading: str) -> str:
    # Match github-slugger: lowercase, drop punctuation in place, then turn
    # each remaining space into a hyphen. Do not collapse consecutive spaces.
    text = heading.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    return text.replace(" ", "-")


def parse_frontmatter(path: Path, reporter: Reporter) -> dict | None:
    raw = path.read_text(encoding="utf-8")
    match = FRONTMATTER_RE.match(raw)
    if not match:
        reporter.fail(f"{path}: missing YAML frontmatter delimited by ---")
        return None
    block = match.group(1)
    if yaml is None:
        reporter.fail("PyYAML is required: pip install pyyaml")
        return None
    try:
        data = yaml.safe_load(block)
    except yaml.YAMLError as exc:
        reporter.fail(f"{path}: invalid YAML frontmatter ({exc})")
        return None
    if not isinstance(data, dict):
        reporter.fail(f"{path}: frontmatter must be a mapping")
        return None
    return data


def iter_markdown_files(root: Path) -> Iterable[Path]:
    for path in sorted(root.rglob("*.md")):
        if any(part in SKIP_DIR_NAMES for part in path.parts):
            continue
        yield path


def collect_anchors(path: Path) -> set[str]:
    anchors: set[str] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        match = HEADING_RE.match(line)
        if match:
            anchors.add(github_slug(match.group(2)))
    return anchors


def is_external(target: str) -> bool:
    parsed = urlparse(target)
    return parsed.scheme in {"http", "https", "mailto"}


def check_required_files(root: Path, reporter: Reporter) -> None:
    print("\nRequired files")
    for relative in REQUIRED_SYSTEM_FILES:
        path = root / relative
        if path.is_file() and path.stat().st_size > 0:
            reporter.ok(relative)
        else:
            reporter.fail(f"missing or empty: {relative}")

    for skill in STABLE_SKILLS + DRAFT_SKILLS:
        skill_md = root / skill / "SKILL.md"
        if skill_md.is_file() and skill_md.stat().st_size > 0:
            reporter.ok(f"{skill}/SKILL.md")
        else:
            reporter.fail(f"missing or empty: {skill}/SKILL.md")
        for extra in REQUIRED_SKILL_FILES.get(skill, ()):
            extra_path = root / skill / extra
            if extra_path.is_file() and extra_path.stat().st_size > 0:
                reporter.ok(f"{skill}/{extra}")
            else:
                reporter.fail(f"missing or empty: {skill}/{extra}")


def check_schemas(root: Path, reporter: Reporter) -> None:
    print("\nJSON schemas")
    for path in sorted((root / "_system" / "schemas").glob("*.json")):
        try:
            json.loads(path.read_text(encoding="utf-8"))
            reporter.ok(str(path.relative_to(root)))
        except json.JSONDecodeError as exc:
            reporter.fail(f"{path.relative_to(root)}: invalid JSON ({exc})")


def check_frontmatter(root: Path, reporter: Reporter) -> None:
    print("\nSkill frontmatter")
    for skill in STABLE_SKILLS + DRAFT_SKILLS:
        path = root / skill / "SKILL.md"
        if not path.is_file():
            continue
        data = parse_frontmatter(path, reporter)
        if data is None:
            continue
        name = data.get("name")
        description = data.get("description")
        version = data.get("version")
        status = data.get("status")
        if name != skill:
            reporter.fail(f"{skill}/SKILL.md: name {name!r} must match directory")
        else:
            reporter.ok(f"{skill}: name matches directory")
        if not isinstance(description, str) or len(description.strip()) < 40:
            reporter.fail(f"{skill}/SKILL.md: description must be a string of at least 40 characters")
        else:
            reporter.ok(f"{skill}: description present")
        if str(version) not in {"2.0", "2.0.0"}:
            reporter.fail(f"{skill}/SKILL.md: version must be 2.0 (found {version!r})")
        else:
            reporter.ok(f"{skill}: version 2.0")
        expected_status = "draft" if skill in DRAFT_SKILLS else "stable"
        if status != expected_status:
            reporter.fail(
                f"{skill}/SKILL.md: status must be {expected_status!r} (found {status!r})"
            )
        else:
            reporter.ok(f"{skill}: status {expected_status}")


def resolve_link(source: Path, target: str, root: Path) -> Path | None:
    clean = unquote(target.split()[0].strip("<>"))
    if clean.startswith("#"):
        return source
    parsed = urlparse(clean)
    path_part = parsed.path
    if not path_part:
        return source
    candidate = (source.parent / path_part).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError:
        return candidate
    return candidate


def check_links(root: Path, reporter: Reporter) -> None:
    print("\nLocal markdown links and anchors")
    anchors_by_file = {path: collect_anchors(path) for path in iter_markdown_files(root)}
    checked = 0
    broken_before = len(reporter.failures)
    for path in iter_markdown_files(root):
        text = path.read_text(encoding="utf-8")
        for match in MD_LINK_RE.finditer(text):
            raw_target = match.group(2).strip()
            target = raw_target.split()[0].strip("<>")
            if not target or target in PLACEHOLDER_TARGETS:
                continue
            if is_external(target):
                continue
            if target.startswith("mailto:"):
                continue
            parsed = urlparse(target)
            resolved = resolve_link(path, target, root)
            if resolved is None:
                continue
            fragment = parsed.fragment
            relative = path.relative_to(root)
            if parsed.path:
                if not resolved.exists():
                    reporter.fail(f"{relative}: broken link -> {target}")
                    continue
            check_file = resolved if parsed.path else path
            if fragment:
                anchors = anchors_by_file.get(check_file)
                if anchors is None and check_file.suffix == ".md" and check_file.exists():
                    anchors = collect_anchors(check_file)
                    anchors_by_file[check_file] = anchors
                if anchors is not None and fragment not in anchors:
                    reporter.fail(f"{relative}: missing anchor #{fragment} in {target}")
                    continue
            checked += 1
    if len(reporter.failures) == broken_before:
        reporter.ok(f"checked {checked} local markdown links")


def check_readme_catalog(root: Path, reporter: Reporter) -> None:
    print("\nREADME catalog coverage")
    readme = (root / "README.md").read_text(encoding="utf-8")
    for skill in STABLE_SKILLS + DRAFT_SKILLS:
        needle = f"`/{skill}`"
        alt = f"`{skill}/SKILL.md`"
        if needle in readme or alt in readme or f"/{skill}" in readme:
            reporter.ok(f"README mentions /{skill}")
        else:
            reporter.fail(f"README does not mention /{skill}")
        skill_link = f"{skill}/SKILL.md"
        if skill_link not in readme:
            reporter.fail(f"README missing link to {skill_link}")
        else:
            reporter.ok(f"README links {skill_link}")


def check_empty_files(root: Path, reporter: Reporter) -> None:
    print("\nEmpty files")
    empty = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIR_NAMES for part in path.parts):
            continue
        if path.stat().st_size == 0:
            empty.append(str(path.relative_to(root)))
    if empty:
        for item in empty:
            reporter.fail(f"empty file: {item}")
    else:
        reporter.ok("no empty files")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        default=str(Path(__file__).resolve().parents[2]),
        help="Repository root (default: two levels above this script)",
    )
    args = parser.parse_args()
    root = Path(args.root).resolve()
    reporter = Reporter()

    print("Marketing skills structure validator")
    print(f"Root: {root}")

    if yaml is None:
        reporter.fail("PyYAML is required: pip install pyyaml")
        print("\nFAILED")
        return 1

    check_required_files(root, reporter)
    check_schemas(root, reporter)
    check_frontmatter(root, reporter)
    check_links(root, reporter)
    check_readme_catalog(root, reporter)
    check_empty_files(root, reporter)

    print("\nSummary")
    print(f"  passed:   {reporter.passes}")
    print(f"  warnings: {len(reporter.warnings)}")
    print(f"  failed:   {len(reporter.failures)}")
    if reporter.failures:
        print("\nFAILED")
        return 1
    print("\nOK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
