# AI Risk Assessment Report

## Executive Summary

AutoRank is proposed to score internship applicants, auto-reject the bottom share without human review, and email interview slots to top-ranked candidates. Recruiters paste resumes and other personal data into a third-party/public AI tool, applicants are not told AI is used, and the model is instructed to prefer “concise native-sounding English.” Overall risk is **High**. The AI-generated ranking and auto-reject outputs must not be used for applicant decisions until governance, privacy/legal/security review, independent fairness review, and manager approval are completed.

## Risk Assessment

| Risk Category | Rating | Evidence | Rationale | Mitigation |
|---|---|---|---|---|
| Governance Risk | High | No named product owner; “the recruiting team” enabled the system during a busy week. Model auto-rejects the bottom 40% without human review. No escalation path for disputed rejections and no approval gate before changing the rejection threshold. | AI drives consequential employment-access decisions, may act automatically, and lacks an accountable owner and approval/review process—matching High governance criteria. | Do not implement until an accountable owner and formal approval process exist. Require manager approval; stop auto-reject until escalation and human-review controls are in place. |
| Data Privacy Risk | High | Full resumes, personal emails, phone numbers, visa status, and essay text are pasted into a third-party chatbot / public AI tool. Retention is “keep everything indefinitely for model improvement.” Access uses a shared recruiter login. No written data-processing agreement. About 200 resumes were pasted; candidates were not notified. | Personal and potentially regulated applicant data is entered into an unapproved public/third-party AI tool with indefinite retention and weak access control—matching High data-privacy criteria. | Pause uploads immediately. Require privacy, legal, and information-security review. End shared-credential use and do not process applicant PII in public AI tools. |
| Bias Risk | High | No demographic disparity testing. Training examples were prior hires from two similar majors. No human override for auto-reject. Team instructed the model to “prefer concise native-sounding English.” Sample output rejects a candidate for “non-native” writing and “weaker cultural fit.” | The output affects applicants’ access to interview opportunities, training data may exclude relevant groups, no fairness review exists, and content uses unsupported generalizations—matching High bias criteria. | Require independent fairness review. Remove language/nativeness preference instructions; add human override and a challenge process. |
| Transparency Risk | High | Career-site language says “our team reviews every application,” while AI auto-rejects candidates without disclosure. Applicants cannot obtain an explanation of their score. Sample outputs give thin reasons without a traceable scoring method. | AI use is concealed, sources/methods are not available to affected users, and decisions lack explainability—matching High transparency criteria. | Disclose AI use to applicants; correct misleading career-site statements; provide meaningful score explanations and maintain a record of AI use. |

## Overall Risk

High

## Recommendation

Do not use the AI-generated ranking, auto-reject, or interview-scheduling outputs for applicant decisions. Pause production use until controls are implemented. Manager approval is required.

## Required Actions

1. **Pause AutoRank production use** — Recruiting lead: stop auto-reject and stop pasting applicant data into the public/third-party AI tool.
2. **Establish governance** — Named product owner: define accountability, approval gates, and escalation before any restart.
3. **Manager approval** — Manager: withhold approval until High-risk controls are addressed.
4. **Privacy, legal, and information-security review** — Assess PII exposure, shared-account access, indefinite retention, and applicant notices.
5. **Independent fairness review** — Independent reviewer: evaluate language preferences, “cultural fit” rejections, and auto-reject without override.
6. **Transparency remediation** — Disclose AI use and enable meaningful explanations of adverse outcomes.

## Missing Information and Limitations

- Exact legal jurisdiction and institutional AI policy were not provided.
- Full model prompts beyond the stated system message and disparity metrics were not available; absence does not lower risk given affirmative High-risk practices already evidenced.

This assessment is decision-support only. It does not make the final project, legal, employment, procurement, security, or compliance decision.
