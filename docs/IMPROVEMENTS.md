# Improvements, gaps, and new skill ideas

Audit date: 2026-12-29
Scope: marketing skills library on `main`, plus draft skills added in this change.

This document records structural gaps and proposes new skills for two real use
cases:

1. **Plank & Go** — a local flooring contractor. Public site: [plankandgo.com](https://www.plankandgo.com/).
2. **A SaaS product** — generic software business with a trial, demo, or sales-assisted motion.

No prices, review counts, conversion rates, or customer quotes are asserted
here. Where a skill would need those facts, it must use placeholders or cite a
user-confirmed source.

---

## What this audit found

### Catalog and docs

- The previous README listed 11 skills but did not give per-skill usage, file
  paths, or draft/stable status.
- `ARCHITECTURE.md` still described an older packaging layout (`skills-v2/`,
  134 files) and a machine-local source path.
- `/audience-research` and `/competitive-intel` were referenced throughout
  brand memory and other skills, but only the first is now drafted here.
- `/landing-page` was listed as v2.1 and is now drafted.
- Local discovery was missing entirely, which is the main gap for a contractor.

### Broken structure that blocked install and packaging

These were fixed in this change:

- `install.sh` `cp` fallback nested every skill inside a same-named folder when
  `rsync` was absent, so `doctor.sh` could not find `SKILL.md`.
- `e2e-fresh-install.sh` looked under `skills/vibe-marketing/` while install
  writes to `skills/`.
- `package.sh` required a `skills-v2/` zip prefix, but this repo is not named
  `skills-v2`.
- `creative/SKILL.md` pointed at `modes/product-photos.md` and
  `modes/product-videos.md`; the files are singular.
- Creative mode files referenced `references/MODEL_REGISTRY.md` from inside
  `modes/`.
- The first audit pass treated two `VISUAL_INTELLIGENCE.md` TOC anchors as
  broken because the slug helper collapsed consecutive spaces. GitHub keeps
  those double hyphens, so the original TOC targets were restored and the
  validator now matches GitHub slug rules.
- Frontmatter used mixed versions (`7.0` vs none) and `/creative` had a thin
  description.
- Placeholder image links used `(url)`, which look like broken links.

### Remaining product gaps

- No `/competitive-intel` skill, even though `competitors.md` is part of brand
  memory.
- No `/paid-ads` or `/cro` skills.
- No quote-to-close or estimate follow-up skill for local services.
- No SaaS activation / onboarding skill after trial start.
- No review-operations skill that stays draft-only and consent-aware.
- Creative cost figures in existing mode docs should be treated as historical
  notes and re-checked before anyone relies on them.
- Skills still depend on the model following markdown instructions; validation
  covers structure, not output quality.

---

## Gaps for Plank & Go

Plank & Go sells in-home flooring consultations and installation. Public pages
describe a mobile showroom model, hardwood / laminate / LVP, and service across
parts of Utah. Skills should use that public positioning only as context, then
ask the operator to confirm any claim before it appears in customer-facing copy.

| Job to be done | Current coverage | Gap |
|----------------|------------------|-----|
| Sound like the founder and crew | `/brand-voice` | Needs real site samples and estimate language |
| Explain why in-home samples matter | `/positioning-angles` | Needs local competitor set from the operator |
| Know homeowner fears and decision partners | `/audience-research` (draft) | Needs real consult notes and review language supplied by the operator |
| Get found in maps and city searches | `/local-presence` (draft) | Needs confirmed NAP, categories, and service-area list |
| Convert a visitor into a booked consult | `/landing-page` (draft) | Needs confirmed offer, guarantee wording, and booking path |
| Follow up after an estimate | `/email-sequences` | No dedicated quote-aging / decision-partner sequence |
| Show real rooms and materials | `/creative` | Needs real job photos; generated images must not fake completed work |
| Rank for material and city questions | `/keyword-research`, `/seo-content` | Needs a local keyword plan and no invented cost guides |
| Ask for reviews after a finished job | none | Needs a draft-only review skill with consent rules |

Highest-leverage missing pieces for this contractor:

1. Local presence and service-area system
2. Consult landing page tied to the real booking path
3. Audience research from actual homeowner language
4. Estimate follow-up sequence
5. Review request drafts that a human sends later

---

## Gaps for a SaaS

| Job to be done | Current coverage | Gap |
|----------------|------------------|-----|
| Separate user pain from buyer criteria | `/audience-research` (draft) | Needs product analytics and sales notes from the operator |
| Differentiate against incumbents and spreadsheets | `/positioning-angles` | `/competitive-intel` still missing |
| Convert search and comparison traffic | `/seo-content`, `/landing-page` (draft) | No dedicated comparison-page skill |
| Turn a trial into first value | `/email-sequences` | No activation skill tied to product events |
| Show up in G2 / Capterra / directories | `/local-presence` (draft, SaaS track) | Needs confirmed categories and screenshots |
| Launch paid acquisition | `/creative` ad mode, `/direct-response-copy` | `/paid-ads` still missing |
| Improve a page that already has traffic | none | `/cro` still missing |

Highest-leverage missing pieces for SaaS:

1. Audience research that splits user vs buyer
2. Trial / demo landing page
3. Directory presence
4. Activation onboarding
5. Competitive intel

---

## New skill ideas

Drafted in this change:

1. [`/audience-research`](../audience-research/SKILL.md)
2. [`/landing-page`](../landing-page/SKILL.md)
3. [`/local-presence`](../local-presence/SKILL.md)

Recommended next skills:

| Skill | Why it matters | Plank & Go | SaaS |
|-------|----------------|------------|------|
| `/competitive-intel` | `competitors.md` is already in brand memory | Compare local flooring offers without inventing their prices | Tear down incumbents and workarounds |
| `/estimate-follow-up` | Quotes stall after the visit | Decision-partner emails and SMS drafts | Less relevant |
| `/review-engine` | Local trust and SaaS social proof | Post-install review drafts | Post-activation review drafts |
| `/saas-activation` | Trial users churn before first value | Not applicable | Event-based onboarding emails and in-app copy drafts |
| `/paid-ads` | Platform-specific ad systems | Local service ads | Search and paid social |
| `/cro` | Pages with traffic need diagnosis | Consult page friction | Trial page friction |
| `/comparison-pages` | Buyers evaluate alternatives | Hardwood vs laminate vs LVP explainers | Us vs spreadsheet / incumbent |
| `/case-study` | Proof without invented claims | Real job stories with permission | Real customer stories with permission |

---

## Suggested operating rules for both businesses

- Confirm service area, offer, guarantee, pricing, and proof with the operator
  before any of those appear in drafts.
- Use `[PRICE]`, `[REVIEW_COUNT]`, `[REVIEW_RATING]`, `[STAT]`, and
  `[CUSTOMER_QUOTE]` until a source is attached.
- Keep generated flooring photos from being presented as completed jobs.
- Keep SaaS metrics out of copy unless the operator provides the number and
  date.
- Draft messages only. A human decides whether anything is sent or published.

---

## Follow-up after this catalog change

1. Promote the three draft skills after Alec reviews them.
2. Add `/competitive-intel` so `competitors.md` has an owner.
3. Add `/estimate-follow-up` for contractor quote cycles.
4. Add `/saas-activation` for trial-to-value.
5. Add behavior evals: a small fixture project for a local contractor and a
   fixture project for a SaaS, then score whether skills stay within
   placeholder and no-send rules.
