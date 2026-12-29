# Marketing Skills Library

Agent skills for brand, copy, SEO, email, creative, and distribution.
Each skill is a `SKILL.md` playbook an agent can follow in Claude Code or a
compatible skills runtime.

This README is the catalog: every skill, what it is for, and how to use it.

Start with [`/start-here`](start-here/SKILL.md) if you want the system to scan
the project and route you. Invoke any other skill directly when you already
know the job.

---

## Quick start

```
/start-here
```

That command scans `./brand/` and `./campaigns/`, asks at most two questions,
and routes to the right skill.

To run a skill yourself, open its `SKILL.md` or invoke `/skill-name`.

Validate the library:

```
pip install pyyaml
python3 _system/scripts/validate_skills.py
bash _system/scripts/e2e-fresh-install.sh
```

Install into a Claude skills directory:

```
bash _system/scripts/install.sh
```

---

## Catalog

### Foundation

#### [`/start-here`](start-here/SKILL.md)

**Purpose:** Orchestrator. Scans project state, builds the brand foundation,
and routes to the right skill or multi-skill workflow.

**Use when:** First run, "what should I do next", or any vague marketing request.

**Usage:**
```
/start-here
/start-here help me set up
/start-here build me a lead magnet funnel
```

**Reads:** all brand files, `.env`, `./campaigns/`
**Writes:** `./brand/stack.md` and routing into other skills
**Status:** stable

#### [`/brand-voice`](brand-voice/SKILL.md)

**Purpose:** Extract or build a voice profile so later content sounds like the
brand, not a generic model.

**Use when:** Starting a project, copy sounds generic, or output must match a
specific person or brand.

**Usage:**
```
/brand-voice
/brand-voice extract from these pages: [URLs or samples]
/brand-voice build a voice for [business]
```

**Reads:** `positioning.md`, `audience.md`
**Writes:** `./brand/voice-profile.md`
**Status:** stable

#### [`/positioning-angles`](positioning-angles/SKILL.md)

**Purpose:** Find the market angle that makes an offer distinct, then save the
chosen angle for later copy and campaigns.

**Use when:** Launching, writing a landing page, crafting an offer, or when
marketing is not converting.

**Usage:**
```
/positioning-angles
/positioning-angles find angles for [offer]
/positioning-angles why isn't this selling?
```

**Reads:** `audience.md`, `competitors.md`, `voice-profile.md`
**Writes:** `./brand/positioning.md`
**References:** [`positioning-angles/references/`](positioning-angles/references/angle-frameworks.md)
**Status:** stable

#### [`/audience-research`](audience-research/SKILL.md)

**Purpose:** Build a sourced buyer profile from customer language, jobs,
objections, and watering holes.

**Use when:** `audience.md` is missing, targeting is fuzzy, or copy could
belong to any brand.

**Usage:**
```
/audience-research
/audience-research homeowners booking an in-home consult
/audience-research SaaS trial users vs economic buyers
```

**Reads:** `positioning.md`, `voice-profile.md`, `competitors.md`
**Writes:** `./brand/audience.md`
**Status:** draft — review before production use

---

### Strategy

#### [`/keyword-research`](keyword-research/SKILL.md)

**Purpose:** Map content territory with keyword clusters, intent, and a
prioritized plan.

**Use when:** Planning SEO, asking what to write about, or looking for content
gaps.

**Usage:**
```
/keyword-research
/keyword-research content strategy for [topic]
/keyword-research what should I write about
```

**Reads:** `positioning.md`, `audience.md`, `competitors.md`
**Writes:** `./brand/keyword-plan.md`, `./campaigns/content-plan/`
**Status:** stable

#### [`/lead-magnet`](lead-magnet/SKILL.md)

**Purpose:** Generate lead magnet concepts and build the actual asset
(checklist, guide, template, quiz, swipe file).

**Use when:** Growing a list, planning top-of-funnel, or asking what to give
away.

**Usage:**
```
/lead-magnet
/lead-magnet ideas for [offer]
/lead-magnet build a checklist for [audience]
```

**Reads:** `voice-profile.md`, `positioning.md`, `audience.md`
**Writes:** `./campaigns/{magnet-name}/`
**References:** [`lead-magnet/references/`](lead-magnet/references/format-examples.md)
**Status:** stable

#### [`/local-presence`](local-presence/SKILL.md)

**Purpose:** Draft local discovery assets (Google Business Profile, NAP,
service-area pages, review-request copy) and SaaS directory listings.

**Use when:** A local business is hard to find, or a SaaS product is missing
from evaluation directories.

**Usage:**
```
/local-presence
/local-presence draft Google Business Profile copy
/local-presence SaaS G2 listing draft
```

**Reads:** `voice-profile.md`, `positioning.md`, `audience.md`
**Writes:** `./campaigns/local-presence/`
**Status:** draft — review before production use. Never sends messages or
publishes listings.

---

### Execution

#### [`/direct-response-copy`](direct-response-copy/SKILL.md)

**Purpose:** Write conversion copy: headlines, landing-page sections, emails,
ads, and CTAs, with variants and a scoring rubric.

**Use when:** Copy needs to sell, a draft feels flat, or you need headline
options.

**Usage:**
```
/direct-response-copy
/direct-response-copy write a landing page for [offer]
/direct-response-copy score this copy
```

**Reads:** `voice-profile.md`, `positioning.md`, `audience.md`, `creative-kit.md`
**Writes:** `./campaigns/{name}/`
**References:** [`direct-response-copy/references/COPYWRITING_PLAYBOOK.md`](direct-response-copy/references/COPYWRITING_PLAYBOOK.md)
**Status:** stable

#### [`/landing-page`](landing-page/SKILL.md)

**Purpose:** Design page architecture and a first complete draft: section
order, proof placement, CTA path, and copy.

**Use when:** A campaign needs a conversion page, not just a block of copy.

**Usage:**
```
/landing-page
/landing-page book-a-consult page for [service]
/landing-page SaaS trial signup page
```

**Reads:** `voice-profile.md`, `positioning.md`, `audience.md`, `creative-kit.md`
**Writes:** `./campaigns/{name}/landing-page.md`
**Status:** draft — review before production use. Does not publish pages.

#### [`/seo-content`](seo-content/SKILL.md)

**Purpose:** Produce long-form content that can rank and still reads like a
person wrote it. Includes SERP analysis, PAA coverage, and schema drafts.

**Use when:** Turning a keyword or brief into an article, or refreshing an
existing piece.

**Usage:**
```
/seo-content
/seo-content write an article for [keyword]
/seo-content refresh [URL or file]
```

**Reads:** `voice-profile.md`, `keyword-plan.md`, `audience.md`
**Writes:** `./campaigns/content/{keyword-slug}.md`
**References:** [`seo-content/references/eeat-examples.md`](seo-content/references/eeat-examples.md)
**Status:** stable

#### [`/email-sequences`](email-sequences/SKILL.md)

**Purpose:** Build welcome, nurture, launch, conversion, re-engagement, and
post-purchase sequences with subject-line variants and timing.

**Use when:** A lead magnet, trial, or purchase needs a follow-up sequence.

**Usage:**
```
/email-sequences
/email-sequences welcome sequence for [lead magnet]
/email-sequences quote follow-up for [service]
```

**Reads:** `voice-profile.md`, `positioning.md`, `audience.md`, `creative-kit.md`
**Writes:** `./campaigns/{sequence-name}/emails/`
**Status:** stable. Drafts emails; does not send them.

#### [`/newsletter`](newsletter/SKILL.md)

**Purpose:** Create newsletter editions and format templates.

**Use when:** Writing an edition, designing a format, or improving a
newsletter.

**Usage:**
```
/newsletter
/newsletter edition about [topic]
/newsletter design a weekly format
```

**Reads:** `voice-profile.md`, `audience.md`, `learnings.md`
**Writes:** `./campaigns/newsletters/{date}-{topic}.md`
**References:** [`newsletter/references/newsletter-examples.md`](newsletter/references/newsletter-examples.md)
**Status:** stable

#### [`/creative`](creative/SKILL.md)

**Purpose:** Route visual production across five modes: product photo, product
video, social graphics, talking head, and ad creative. Falls back to prompts
when no Replicate token is set.

**Use when:** You need images, video, graphics, or ad variants.

**Usage:**
```
/creative
/creative product photos for [product]
/creative ad creative for [campaign]
```

**Reads:** `voice-profile.md`, `positioning.md`, `creative-kit.md`, `stack.md`
**Writes:** `./brand/creative-kit.md`, campaign creative files
**Modes:**
- [`modes/product-photo.md`](creative/modes/product-photo.md)
- [`modes/product-video.md`](creative/modes/product-video.md)
- [`modes/social-graphics.md`](creative/modes/social-graphics.md)
- [`modes/talking-head.md`](creative/modes/talking-head.md)
- [`modes/ad-creative.md`](creative/modes/ad-creative.md)
**References:** [`MODEL_REGISTRY.md`](creative/references/MODEL_REGISTRY.md), [`VISUAL_INTELLIGENCE.md`](creative/references/VISUAL_INTELLIGENCE.md)
**Status:** stable

---

### Distribution

#### [`/content-atomizer`](content-atomizer/SKILL.md)

**Purpose:** Turn one source piece into platform-specific posts for LinkedIn,
X, Instagram, TikTok, YouTube, Threads, Bluesky, and Reddit.

**Use when:** A blog post, newsletter, podcast, or video should be
distributed.

**Usage:**
```
/content-atomizer
/content-atomizer repurpose [file or URL]
/content-atomizer LinkedIn post from this
```

**Reads:** `voice-profile.md`, `creative-kit.md`, `learnings.md`, `stack.md`
**Writes:** per-platform campaign files
**References:** [`content-atomizer/references/platform-playbook.md`](content-atomizer/references/platform-playbook.md)
**Status:** stable. Drafts posts; does not publish or schedule unless the user
explicitly asks and a connected tool is confirmed.

---

## How the skills chain

```
Foundation    /brand-voice  /positioning-angles  /audience-research (draft)
     |
Strategy      /keyword-research  /lead-magnet  /local-presence (draft)
     |
Execution     /direct-response-copy  /landing-page (draft)  /seo-content
              /email-sequences  /newsletter  /creative
     |
Distribution  /content-atomizer  /creative (ad mode)
```

Typical chains:

- Lead magnet funnel: `/lead-magnet` → `/landing-page` or `/direct-response-copy` → `/email-sequences` → `/content-atomizer`
- Local consult funnel: `/audience-research` → `/local-presence` → `/landing-page` → `/email-sequences`
- SaaS trial funnel: `/audience-research` → `/positioning-angles` → `/landing-page` → `/email-sequences`
- Content system: `/keyword-research` → `/seo-content` → `/content-atomizer` → `/newsletter`

---

## Shared system files

| File | Role |
|------|------|
| [`_system/brand-memory.md`](_system/brand-memory.md) | How skills read and write `./brand/` |
| [`_system/output-format.md`](_system/output-format.md) | Terminal output structure |
| [`_system/schemas/`](_system/schemas/voice-profile.schema.json) | JSON Schema contracts |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | System design notes |
| [`docs/IMPROVEMENTS.md`](docs/IMPROVEMENTS.md) | Gaps and new skill ideas |

Brand memory lives in the **user's project**, not in this repo:

- `./brand/voice-profile.md`
- `./brand/positioning.md`
- `./brand/audience.md`
- `./brand/competitors.md`
- `./brand/creative-kit.md`
- `./brand/stack.md`
- `./brand/keyword-plan.md`
- `./brand/assets.md`
- `./brand/learnings.md`

---

## Requirements

**Required**

- A skills-capable agent runtime (Claude Code or equivalent)

**Optional**

- `REPLICATE_API_TOKEN` for live `/creative` generation
- Email, analytics, or scheduling keys if the user wants those skills to detect connected tools

Every skill can still produce portable markdown without those keys.

---

## Validation and packaging

| Script | What it does |
|--------|----------------|
| [`_system/scripts/validate_skills.py`](_system/scripts/validate_skills.py) | Checks skill folders, frontmatter, required files, local links, and README catalog coverage |
| [`_system/scripts/install.sh`](_system/scripts/install.sh) | Copies skills into `~/.claude/skills` (override with `TVM_INSTALL_HOME`) |
| [`_system/scripts/doctor.sh`](_system/scripts/doctor.sh) | Health-checks an installation |
| [`_system/scripts/e2e-fresh-install.sh`](_system/scripts/e2e-fresh-install.sh) | Isolated install + doctor + manifest test |
| [`_system/scripts/package.sh`](_system/scripts/package.sh) | Builds a zip of the library |

CI runs the validator, the fresh-install test, and the packager on every push
and pull request.

---

## Guardrails for generated marketing

- Do not invent prices, reviews, statistics, or customer claims. Use clearly marked placeholders.
- Skills draft assets. They do not send email or SMS, post publicly, or change production systems unless a human later chooses to do that outside this library.
- Draft skills (`audience-research`, `landing-page`, `local-presence`) are in the catalog for review and should be treated as drafts.

---

## FAQ

**How do I update brand voice after it is set?**
Run `/brand-voice` again. It should detect the existing profile and offer a targeted update.

**How do I connect the creative engine?**
Set `REPLICATE_API_TOKEN` in the environment. Without it, `/creative` returns prompts and briefs.

**Where do campaign files go?**
`./campaigns/{campaign-name}/` in the user's project. Assets are also listed in `./brand/assets.md`.

**What is still missing?**
See [`docs/IMPROVEMENTS.md`](docs/IMPROVEMENTS.md). Planned skills include `/competitive-intel`, `/paid-ads`, and `/cro`.

---

## Version

v2.0 catalog refresh.

11 stable skills, 3 draft skills, 5 creative modes, shared brand memory, and
structure validation in CI.
