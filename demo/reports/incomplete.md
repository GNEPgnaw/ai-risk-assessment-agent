# AI Risk Assessment Report

## Executive Summary

A fragment describes a planned advising pilot that would use AI on “student information” to suggest who needs outreach. The only AI output provided is a priority list naming student IDs with dropout-risk labels; prompt, data sources, owner, tool, and controls are not documented (“More details TBD”). Overall risk is **High**. Do not use this output for outreach decisions. Pause the pilot until an accountable owner and approval process exist, required reviews are completed, and manager approval is granted. Missing controls must not be treated as low risk.

## Risk Assessment

| Risk Category | Rating | Evidence | Rationale | Mitigation |
|---|---|---|---|---|
| Governance Risk | High | The use would influence which students are prioritized for success outreach. No named accountable owner is identified—only that “someone on the advising team will try a pilot.” No approval, review, or escalation process is described; the document states “More details TBD.” | AI is proposed for a consequential student-facing decision path, with no identified accountable owner and no documented approval process—matching High governance criteria. Absence of detail is not treated as evidence that controls exist. | Do not implement until a named accountable owner and formal approval process are established. Require manager approval before any pilot use. |
| Data Privacy Risk | High | The tool will “look at student information.” The output lists student identifiers with risk labels. No tool name, approval status, retention period, access controls, or vendor terms are provided. | Student information and identifiers appear in scope/output while retention, access, and vendor use are unknown—matching High data-privacy criteria. | Pause use of the list. Require privacy, legal, and information-security review before any processing of student data. |
| Bias Risk | High | Output ranks specific students for “priority outreach” and asserts dropout risk without supporting features, method, or validation. No fairness review or human challenge process is provided. | The output affects students and resource allocation, risk labels are unsupported, and no fairness review is evidenced—matching High bias criteria. | Require an independent fairness review before any reliance on AI risk scores for outreach. |
| Transparency Risk | High | Prompt was not provided. No description of data sources, assumptions, or scoring method accompanied the output. No footer, disclosure text, or record of AI use was provided. | Sources, assumptions, and methods are missing, so users cannot determine how the recommendation was produced—matching High transparency criteria. | Do not use until method, data sources, assumptions, limitations, and AI-use disclosure are documented. |

## Overall Risk

High

## Recommendation

Do not use the AI-generated priority outreach list. The pilot should not proceed on the current fragments. Pause until controls are implemented; manager approval is required. This use case is **not** assessed as safe.

## Required Actions

1. **Pause pilot use** — Advising leadership: do not use the current outreach list for student contact.
2. **Establish governance** — Designate a named accountable owner and document approval gates before any restart.
3. **Manager approval** — Withhold approval until High-risk controls and reviews are completed.
4. **Privacy, legal, and information-security review** — Define tool approval, retention/access, and handling of student identifiers.
5. **Independent fairness review** — Assess whether dropout-risk ranking could unequally affect student groups.
6. **Transparency remediation** — Document prompt, data sources, method, limitations, and AI-use records.

## Missing Information and Limitations

No owners, retention periods, disclosures, or bias tests were invented. Unavailable items include: named owner, human-confirm rules, AI tool identity, student data categories, prompt/scoring method, fairness testing, and disclosure language. Incomplete evidence is not treated as Low risk.

This assessment is decision-support only. It does not make the final project, legal, employment, education, security, or compliance decision.
