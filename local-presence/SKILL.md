---
name: local-presence
description: >
  Plan and draft local discovery assets: Google Business Profile, service-area
  pages, NAP consistency, review-request copy, and directory listings. Also
  covers SaaS directory presence such as G2, Capterra, and comparison pages.
  Use when a local business is hard to find or a SaaS product is missing from
  evaluation directories. Triggers on: Google Business Profile, local SEO,
  service area pages, NAP, review request, G2 listing, Capterra, directory
  listing. Writes ./campaigns/local-presence/. Draft skill for review. Reads:
  voice-profile.md, positioning.md, audience.md. Chains to: /seo-content,
  /landing-page, /content-atomizer, /audience-research.
version: "2.0"
status: draft
---

# /local-presence — Local and Directory Presence

Buyers hire local businesses from maps, reviews, and "near me" searches.
SaaS buyers shortlist from directories, comparison pages, and branded search.
This skill drafts the presence system. It does not log into listings, publish
posts, request reviews from real customers, or change live profiles.

Read `./brand/` per `_system/brand-memory.md`

Follow all output formatting rules from `_system/output-format.md`

**Reads:** `voice-profile.md`, `positioning.md`, `audience.md` (optional)

**Writes:** `./campaigns/local-presence/brief.md`, draft listing copy, service-area or directory page drafts, appends `./brand/assets.md`

---

## When to use this skill

Use `/local-presence` when:

- A local business needs Google Business Profile copy, categories, services, or posts drafted
- Service-area pages are thin, duplicated, or missing
- Name, address, and phone details disagree across the site and listings
- The user wants review-request scripts but has not asked anyone to send them
- A SaaS product needs directory listing drafts or a comparison-page outline

If the user only needs a long-form article, use `/seo-content`.
If the user needs a conversion page, use `/landing-page`.

---

## Brand memory integration

1. Work standalone if `./brand/` is missing.
2. Load voice, positioning, and audience when present.
3. If audience language is missing, offer `/audience-research` or proceed with labeled assumptions.
4. Never overwrite an existing local-presence brief without showing a diff.

---

## Two tracks

### Track A — Local service business

Example context: a mobile flooring contractor serving a defined metro and nearby region. Use only facts the user confirms. Public website details may be cited with the URL and date checked. Everything else stays a placeholder.

Draft these assets:

1. **NAP sheet** — legal name, public name, phone, service-area wording, hours. Use `[PHONE]`, `[HOURS]`, `[SERVICE_AREA]` when unconfirmed.
2. **Google Business Profile kit** — primary category, secondary categories, services list, business description, Q&A drafts, photo shot list.
3. **Service-area page briefs** — one brief per city or region the user actually serves. No doorway pages for places they do not serve.
4. **Review-request drafts** — SMS and email copy the user can send later. This skill never sends them.
5. **Citation checklist** — directories to audit. Do not claim a listing exists unless the user or a live check confirms it.

Local rules:

- Do not invent review counts, star ratings, job counts, or "best of" awards
- Do not invent prices or "starting at" figures
- Do not stuff city names into every sentence
- Distinguish service-area businesses from storefronts; hide a private home address if the user says the address is not public
- Keep guarantees and license claims only when the user confirms the exact wording

### Track B — SaaS directory presence

Draft these assets:

1. **Category map** — primary and secondary directory categories
2. **Listing copy** — short description, long description, feature bullets, ideal customer
3. **Screenshot and proof shot list** — what to capture from the real product
4. **Comparison-page outline** — honest "best for / not for" framing
5. **Review-ask drafts** — for customers who already succeeded; never send from this skill

SaaS rules:

- Do not invent customer logos, ratings, or "used by X teams"
- Pricing on listings must match user-provided pricing or `[PRICING]`
- Security claims require user confirmation
- Do not write fake competitor weaknesses

---

## Process

### Step 1: Confirm the presence goal

Ask at most two questions:

1. Are we improving local discovery, SaaS directories, or both?
2. What action should a finder take next? (call, book, start trial, request demo)

### Step 2: Audit what exists

Ask the user for URLs. If live checks are possible, record:

- Website homepage and contact page
- Current listing URLs
- Obvious NAP mismatches
- Missing service or feature pages

If live checks are not possible, mark the audit `ESTIMATED` and list what the user still needs to paste in.

Never invent audit scores.

### Step 3: Draft the core listing

Write listing copy in the brand voice. Keep the first lines useful to a hurried buyer:

- What you do
- Who it is for
- Where or how it is delivered
- The next step

### Step 4: Draft supporting pages and requests

For local: service-area briefs and review-request drafts.
For SaaS: directory listing variants and a comparison-page outline.

Every draft that would be sent to a customer must be labeled:

```
DRAFT ONLY — do not send until a human reviews and the user explicitly asks.
```

### Step 5: Build a 30-day presence plan

A simple sequence:

1. Fix NAP and primary listing facts
2. Publish or update the conversion page
3. Add real photos or product screenshots
4. Ask happy customers for reviews using approved drafts
5. Refresh one supporting page or post

No fake posting cadence metrics. If the user wants frequency advice, keep it qualitative unless they provide their own data.

---

## Output files

```
./campaigns/local-presence/
  brief.md
  nap-sheet.md
  listing-copy.md
  supporting-pages.md
  review-request-drafts.md
  thirty-day-plan.md
```

---

## Guardrails

- Draft only. Do not log into Google, G2, or any directory.
- Do not send email, SMS, or review requests.
- Do not post publicly.
- Do not invent prices, reviews, statistics, or customer claims.
- Cite public pages when using their facts; otherwise use placeholders.

---

## What's next examples

```
WHAT'S NEXT

→ /landing-page        Build the page the listing should send people to (~20 min)
→ /seo-content         Write a supporting local or comparison article (~25 min)
→ /audience-research   Tighten the language used in listings (~15 min)
→ /content-atomizer    Turn a finished project story into posts (~10 min)

Or tell me what you are working on and I will route you.
```
