---
name: audience-research
description: >
  Build a buyer profile from real audience language, jobs-to-be-done, objections,
  and watering holes. Use when copy feels generic, targeting is fuzzy, or other
  skills ask for audience.md. Triggers on: who is my customer, audience research,
  buyer persona, mine reviews, jobs to be done, voice of customer, what do they
  care about. Writes ./brand/audience.md. Draft skill for review. Reads:
  positioning.md, voice-profile.md, competitors.md. Chains to: /positioning-angles,
  /direct-response-copy, /keyword-research, /landing-page, /local-presence.
version: "2.0"
status: draft
---

# /audience-research — Buyer Profile Engine

Copy fails when it talks about the product instead of the person deciding.
This skill builds a usable audience file from evidence: reviews, sales notes,
support tickets, community threads, and on-site search language.

It does **not** invent demographics, quotes, prices, or statistics. If a claim
cannot be sourced, it is written as a clearly marked placeholder.

Read `./brand/` per `_system/brand-memory.md`

Follow all output formatting rules from `_system/output-format.md`

**Reads:** `positioning.md`, `voice-profile.md`, `competitors.md` (optional)

**Writes:** `./brand/audience.md`, appends `./brand/assets.md`

---

## When to run this skill

Run `/audience-research` when:

- Other skills note that `audience.md` is missing
- Landing pages, ads, or emails sound like they could belong to any brand
- You are entering a new segment (homeowners vs property managers; SMB vs enterprise)
- Sales conversations keep stalling on the same unspoken objection

Do not run this skill to fabricate a persona deck. A short, sourced profile beats
a fictional biography.

---

## Brand memory integration

On every invocation:

1. Check whether `./brand/` exists. If not, proceed standalone and say so.
2. Load `positioning.md` if present — research should test the current angle, not rubber-stamp it.
3. Load `voice-profile.md` if present — capture audience language separately from brand language.
4. Load `competitors.md` if present — note which alternatives buyers already compare.
5. If `./brand/audience.md` exists, summarize it and ask whether to refresh, extend a segment, or rebuild.

Never overwrite `audience.md` without showing a diff and getting confirmation.

---

## Research modes

Show the research signal from `_system/brand-memory.md` before findings.

### LIVE mode

Use when web search, review pages, CRM exports, or the user's own notes are available.

Collect from sources the user can actually access:

- The brand's own site, FAQ, and booking or signup flow
- Public reviews the user points to (do not scrape private data)
- Sales call notes, estimate follow-ups, support tickets, lost-deal reasons
- Community threads where the buyer describes the problem in their own words
- Competitor pages only to see which promises buyers already hear

### ESTIMATED mode

Use when no live sources are available. Label every finding `ESTIMATED`.
Ask the user for 3-5 real customer phrases before treating the profile as final.

---

## Two business tracks

Detect the business type from the user or from brand memory. Then follow the matching track. If both apply, build two segments.

### Track A — Local service business

Use for contractors, clinics, studios, and home services. Example context: a mobile flooring contractor that sells in-home consultations.

Research questions:

- What job is the buyer hiring the company to do? (replace worn floors, survive pets and kids, avoid a showroom visit)
- What do they fear? (wrong color in their lighting, surprise change orders, mess, delays, a crew they never met)
- Who else is in the decision? (spouse, landlord, property manager, HOA)
- What proof do they ask for before booking? (license, insurance, reviews, photos of similar rooms)
- What local language do they use? (city, neighborhood, "in my house", "with the dog")

Outputs for this track must include:

- Primary homeowner segment
- Secondary segment if relevant (landlord, remodel in progress, commercial suite)
- Booking objections
- Proof assets the business already has vs still needs — use `[PROOF_ASSET]` placeholders when unknown

### Track B — SaaS

Use for software products with a signup, trial, or demo motion.

Research questions:

- What workflow is broken today, and what tool is the workaround?
- Who feels the pain vs who signs the contract?
- What event triggers a search? (new hire, failed audit, missed SLA, tool sunset)
- What does "success in week one" look like?
- Which alternatives show up in evaluations? (spreadsheet, incumbent suite, doing nothing)

Outputs for this track must include:

- User persona and buyer persona when they differ
- Activation moment
- Evaluation criteria
- Switching costs and security/procurement objections

---

## Process

### Step 1: Scope the segment

Ask at most two questions:

1. What does the business sell, and to whom?
2. Which decision are we trying to improve? (book a consult, start a trial, reply to a quote, choose a plan)

Then start research. Do not open with a 20-question interview.

### Step 2: Collect voice-of-customer phrases

Build a phrase bank. Each row needs a source or a placeholder:

```
PHRASE BANK
├── "[exact phrase]"     source: [URL or note]     theme: [fear|desire|job|objection]
├── "[exact phrase]"     source: [URL or note]     theme: ...
└── "[PLACEHOLDER — need real customer language]"
```

Rules:

- Prefer the customer's words over marketing paraphrase
- Never invent a testimonial
- Never invent a review count, star rating, or conversion rate
- If a public page lists a rating, cite the page and date checked; otherwise use `[REVIEW_RATING]` and `[REVIEW_COUNT]`

### Step 3: Map jobs, pains, and desired progress

For each segment, fill:

| Field | What to capture |
|-------|-----------------|
| Job to be done | The progress they want, not the product category |
| Current workaround | What they do today |
| Trigger | Why now |
| Anxieties | What could go wrong |
| Desired proof | What would make the next step feel safe |
| Language to use | Words they actually say |
| Language to avoid | Insider jargon, hype, unverifiable claims |

### Step 4: Identify watering holes

List where this audience already pays attention. For local services this is often Google Business Profile, neighborhood groups, and referral partners. For SaaS this is often search, comparison pages, communities, and review directories.

Do not invent audience size numbers. Use `[AUDIENCE_SIZE]` if a count is unknown.

### Step 5: Write audience.md

Save a human-readable profile:

```markdown
# Audience Profile
Updated: [date]
Research mode: LIVE | ESTIMATED

## Primary segment
- Name: [segment name]
- Job to be done: ...
- Trigger: ...
- Anxieties: ...
- Decision partners: ...

## Voice of customer
- Phrases: ...
- Words to use: ...
- Words to avoid: ...

## Objections
1. ...
2. ...

## Proof they ask for
- Available: ...
- Missing: [PROOF_ASSET]

## Watering holes
- ...

## Open questions
- ...
```

Also write a short JSON sidecar only if the user asks for structured output. Markdown is the source of truth.

### Step 6: Recommend the next skill

- Weak differentiation → `/positioning-angles`
- Need a conversion page → `/landing-page`
- Local discovery gaps → `/local-presence`
- Need search topics → `/keyword-research`
- Need copy variants → `/direct-response-copy`

---

## Output format

Use the four standard sections: Header, Content, Files Saved, What's Next.

In Content, show:

1. Research mode
2. Segment summary
3. Phrase bank (sourced or placeholder)
4. Objections and proof gaps
5. Recommended next skill

---

## Guardrails

- Do not invent prices, reviews, statistics, or customer claims
- Do not contact customers, post publicly, or send messages
- Do not treat competitor marketing as proof of customer belief
- Mark every unsourced number as a placeholder
- Keep local-service and SaaS segments separate unless the user asks to merge them

---

## What's next examples

```
WHAT'S NEXT

→ /positioning-angles   Turn this audience into a market angle (~10 min)
→ /landing-page         Build a page around the primary job and objection (~20 min)
→ /local-presence       Align local listings with the language buyers use (~15 min)

Or tell me what you are working on and I will route you.
```
