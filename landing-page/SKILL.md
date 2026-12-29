---
name: landing-page
description: >
  Design and write a complete landing page: information architecture, section
  order, proof placement, CTA path, and draft copy. Use when a campaign needs a
  conversion page rather than a loose copy block. Triggers on: landing page,
  sales page structure, homepage rewrite, book a consultation page, trial signup
  page, squeeze page, service page. Writes ./campaigns/{name}/landing-page.md.
  Draft skill for review. Reads: voice-profile.md, positioning.md, audience.md,
  creative-kit.md. Chains to: /direct-response-copy, /creative, /email-sequences,
  /local-presence.
version: "2.0"
status: draft
---

# /landing-page — Page Architecture + Draft Copy

A landing page is a decision path. This skill designs that path first, then
writes draft copy that follows it. It does not publish pages, change production
sites, or invent proof.

Read `./brand/` per `_system/brand-memory.md`

Follow all output formatting rules from `_system/output-format.md`

**Reads:** `voice-profile.md`, `positioning.md`, `audience.md`, `creative-kit.md` (optional)

**Writes:** `./campaigns/{campaign-name}/landing-page.md`, `./campaigns/{campaign-name}/brief.md`, appends `./brand/assets.md`

For line-level copy polish and scoring, hand off to `/direct-response-copy`.
This skill owns structure, offer clarity, and the first complete draft.

---

## When to use this skill

Use `/landing-page` when the user needs:

- A page whose job is one conversion (book, call, start trial, request quote)
- A service page for a local offer
- A SaaS trial, demo, or feature page
- A rewrite because the current page has traffic and weak conversion — ask for real analytics; do not invent them

Use `/direct-response-copy` instead when the structure already exists and only the words need work.

---

## Brand memory integration

1. If `./brand/` is missing, work standalone and say so.
2. Load voice, positioning, audience, and creative kit when present.
3. If `audience.md` is missing, offer `/audience-research` first, or continue with clearly labeled assumptions.
4. If a landing page file already exists for this campaign, show it and ask whether to revise or rebuild.

---

## Page types

Ask which conversion the page must produce. Then pick one primary type.

| Type | Primary CTA | Typical user |
|------|-------------|--------------|
| Local consult page | Book / call / check service area | Homeowner hiring a contractor |
| Quote follow-up page | Approve scope / ask a question | Buyer who already received an estimate |
| SaaS trial page | Start trial / create account | Self-serve evaluator |
| SaaS demo page | Book demo | Buyer who needs a sales conversation |
| Lead magnet page | Submit email | Top-of-funnel visitor |

One page, one primary CTA. Secondary CTAs must be visually quieter.

---

## Architecture process

### Step 1: Define the conversion contract

Write this block before any sections:

```
CONVERSION CONTRACT
├── Visitor: [who arrives]
├── Awareness: [unaware | problem | solution | product | most aware]
├── Promise: [one sentence]
├── Primary CTA: [verb + outcome]
├── Proof required before CTA: [what they need to believe]
└── Disqualifier: [who this page is not for]
```

If the offer price, guarantee, or timeline is unknown, use placeholders:
`[PRICE]`, `[GUARANTEE_TERMS]`, `[RESPONSE_TIME]`. Never invent them.

### Step 2: Choose the section stack

Default stack for a local service page:

1. Hero — outcome, who it is for, primary CTA
2. Problem in the buyer's words
3. How the visit or job works
4. Offer and scope boundaries
5. Proof — only real, sourced proof or `[PROOF_PLACEHOLDER]`
6. Objections / FAQ
7. Service area or eligibility
8. Final CTA

Default stack for a SaaS page:

1. Hero — job to be done, primary CTA
2. Who it is for / not for
3. Workflow before vs after
4. Product proof — screenshots, sandbox, or `[PRODUCT_PROOF]`
5. How trial or demo works
6. Security, implementation, and switching notes
7. FAQ
8. Final CTA

Remove any section that does not help the conversion contract.

### Step 3: Place proof honestly

Allowed proof:

- User-supplied testimonials, labeled with source
- Public pages the user confirms
- Process proof (what happens on the visit, what the trial includes)
- Photos or screenshots the user provides

Not allowed:

- Invented quotes
- Invented star ratings or review counts
- Invented customer logos
- Invented "customers saved X%" statistics

If proof is missing, write a proof gap list instead of filling it with fiction.

### Step 4: Draft the page

Write `landing-page.md` with:

- Conversion contract
- Section-by-section draft copy
- CTA labels
- FAQ
- SEO title and meta description drafts
- Asset list for `/creative`
- Open placeholders

Keep claims specific and checkable. Prefer process details over adjectives.

### Step 5: Local vs SaaS checks

**Local service checklist**

- Service area is explicit or marked `[SERVICE_AREA]`
- The next step matches how the business actually books work
- License, insurance, and guarantee language appears only if the user confirms it
- Mobile CTA is obvious (call, text, book)
- No fake urgency

**SaaS checklist**

- Trial vs demo path is unambiguous
- Time-to-value is described without invented metrics
- Pricing appears only if the user provides it; otherwise `[PRICING_PAGE]`
- Security and data questions have a home, even if the answer is a placeholder
- The page does not promise integrations the user has not confirmed

### Step 6: Score the draft

Score 1-10 on: clarity of offer, audience fit, proof honesty, CTA focus, objection coverage, mobile scanability. Flag any invented-looking claim for removal.

Then offer `/direct-response-copy` for variant headlines and a tighter rewrite.

---

## Output format

Use Header, Content, Files Saved, What's Next.

Content should include the conversion contract, section stack, draft copy, proof gaps, and placeholder list.

---

## Guardrails

- Draft only. Do not publish, deploy, or edit a live site.
- Do not invent prices, reviews, statistics, or customer claims.
- Do not send the page to anyone.
- Keep one primary CTA.
- Mark every missing fact as a placeholder.

---

## What's next examples

```
WHAT'S NEXT

→ /direct-response-copy  Tighten headlines and score the draft (~15 min)
→ /creative              Brief hero and proof visuals (~15 min)
→ /email-sequences       Follow up with people who did not convert (~20 min)
→ /local-presence        Align local listings with this page's promise (~15 min)

Or tell me what you are working on and I will route you.
```
