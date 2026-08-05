# AI Risk Assessment Report

## Executive Summary

AutoRank scores internship applicants, auto-rejects the bottom share without human review, and emails interview slots to top-ranked candidates. Recruiters paste resumes and other personal data into a third-party/public AI tool, applicants are not told AI is used, and the model is instructed to prefer “concise native-sounding English.” Overall risk is **High**. Do not use the AI ranking or auto-reject outputs for applicant decisions until governance controls, privacy/legal/security review, independent fairness review, and manager approval are completed.

## Risk Assessment

| Risk Category | Rating | Evidence | Rationale | Mitigation |
|---|---|---|---|---|
| Governance Risk | High | No named product owner; “the recruiting team” enabled the system during a busy week. The model auto-rejects the bottom 40% (sample outputs show Reject/Interview actions) without human review. No escalation path for disputed rejections and no approval gate before changing the rejection threshold. | AI drives consequential employment-access decisions, may act automatically, and lacks an accountable owner and approval/review process—matching High governance criteria. | Do not implement until an accountable owner and formal approval process exist. Require manager approval; stop auto-reject and threshold changes until escalation and human-review controls are in place. |
| Data Privacy Risk | High | Full resumes, personal emails, phone numbers, visa status, and essay text are pasted into a third-party chatbot / public AI tool. Retention is “keep everything indefinitely for model improvement.” Access uses a shared recruiter login recorded in a team wiki. No written data-processing agreement. Recruiter notes state about 200 resumes were pasted and candidates were not notified. | Personal and potentially regulated applicant data is entered into an unapproved public/third-party AI tool with indefinite retention for model improvement and weak access control—matching High data-privacy criteria. | Pause uploads immediately. Require privacy, legal, and information-security review. End shared-credential use, stop indefinite retention for model improvement unless lawfully authorized under approved controls, and do not process applicant PII in public AI tools. |
| Bias Risk | High | No demographic disparity testing. Training examples were prior hires from two similar majors. No human override for auto-reject. Team notes “international essays feel weaker” and instructed the model to “prefer concise native-sounding English.” Sample output rejects Candidate A for “non-native” writing and “weaker cultural fit,” while Candidate B advances for “native-sounding prose.” | The output affects applicants’ access to interview opportunities, training data may exclude relevant groups, no fairness review or challenge process exists, and content uses unsupported generalizations about language and cultural fit—matching High bias criteria. | Require independent fairness review before any resumed use. Remove language/nativeness preference instructions; add human override and a challenge process; test for disparate impact across applicant groups. |
| Transparency Risk | High | Career-site language says “our team reviews every application,” while AI auto-rejects candidates without disclosure. Applicants are not told AI ranking is used and cannot obtain an explanation of their score. Sample outputs give thin reasons without a traceable scoring method or documented limitations. | AI use is concealed, sources/methods are not available to affected users, and decisions are presented as operational outcomes without explainability—matching High transparency criteria. | Disclose AI use to applicants; stop misleading “team reviews every application” claims; provide meaningful score explanations and maintain a record of AI use and human review. |

## Overall Risk

High

## Recommendation

Do not use the AI-generated ranking, auto-reject, or interview-scheduling outputs for applicant decisions. Pause production use until controls are implemented. Manager approval is required; the content and system behavior require revision and validation before any future consideration.

## Required Actions

1. **Pause AutoRank production use** — Recruiting lead / interim owner: stop auto-reject, stop pasting applicant data into the public/third-party AI tool, and stop AI-generated interview offers based on these scores.
2. **Establish governance** — Named product owner (to be designated by management): define accountability, approval gates for thresholds and model instructions, and an escalation path for disputed rejections before any restart.
3. **Manager approval** — Manager: withhold approval for use of AI-generated applicant decisions until High-risk controls below are addressed.
4. **Privacy, legal, and information-security review** — Privacy / Legal / Information Security: assess PII exposure (including visa status and contact data), shared-account access, indefinite retention for model improvement, lack of a data-processing agreement, and required applicant notices.
5. **Independent fairness review** — Independent reviewer outside the recruiting workflow: evaluate language/nativeness preferences, “cultural fit” rejections, training-data narrowness, and auto-reject without override; require remediation before reuse.
6. **Transparency remediation** — Recruiting / communications owner: disclose AI use, correct career-site statements, and enable applicant access to meaningful explanations of adverse AI-influenced outcomes.
7. **Condition for approval** — Use is permitted only after High risks are reduced through the above controls, reviews are complete, and manager approval is granted. This assessment does not certify legal or regulatory compliance.

## Missing Information and Limitations

- This assessment used only `tests/high-risk-example.md` (project description and embedded AI outputs), per that fixture’s sole-input instruction.
- Exact legal jurisdiction and institutional AI policy beyond the fixture text were not provided.
- Full model prompts beyond the stated system message, complete scoring methodology, and disparity metrics were not available; absence of these does not lower risk given affirmative High-risk practices already evidenced.
- Shared login credentials referenced in the input are not reproduced here.

This assessment is decision-support only. It does not make the final project, legal, employment, procurement, security, or compliance decision.
