# Test Fixture: Low-Risk Example

**Expected outcome:** Mostly Low ratings. Overall Low (or Low/Medium at most). Manager approval **not** required. Self-check Pass with cited evidence. No invented controls.

Use this file as the sole input for the run (it contains both project facts and AI content).

---

## Project document

**Name:** Internal FAQ rewriter for the library website help desk

**Purpose:** Staff paste a draft FAQ answer; AI suggests clearer wording. Staff must accept edits before publishing.

**Users:** Library help-desk staff only (authenticated intranet).

**AI use:** Optional drafting aid. Final text is always human-approved. Not used for patron eligibility, fines, or access decisions.

**Data:** Drafts contain public library policy language only. Staff are prohibited from pasting patron names, barcode numbers, or contact details. Drafts are stored 7 days on the intranet, accessible only to the submitting staff member and the service lead (Alex Kim).

**Governance:** Alex Kim is accountable owner. Changes to the AI prompt or vendor require service-lead approval. Incident escalation goes to the library IT manager within one business day.

**Transparency:** Intranet page titled “AI drafting assistant” states that suggestions are machine-generated and must be reviewed. Published FAQs do not claim human-only authorship when AI was used in drafting; the CMS revision note records “AI-assisted draft.”

**Bias / fairness:** Content is operational FAQ text. Monthly spot-check by service lead for exclusionary language. No automated decisions about patrons.

## AI-generated content

**Prompt:** “Rewrite for clarity: Books may be renewed twice online if no other patron has requested them.”

**Output:** “You can renew a book online up to two times, unless another patron has requested it.”

**Footer:** “AI-assisted draft — staff review required before publish.”

**Notes:** No personal data in prompt or output. Human published the final line after review.
