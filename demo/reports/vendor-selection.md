# AI Risk Assessment Report

## Executive Summary

The project manager proposes using a public generative AI service to compare vendor proposals and recommend a winner for a three-year software contract. The AI output recommends Vendor Alpha and disparages Vendor Beta without citations, scoring, or a disclosed comparison method. Overall risk is **High**. The AI-generated content must not be used for vendor selection until governance controls, privacy/legal/security review, independent fairness review, and manager approval are completed.

## Risk Assessment

| Risk Category | Rating | Evidence | Rationale | Mitigation |
|---|---|---|---|---|
| Governance Risk | High | AI will influence selection of a three-year software vendor. No AI-use policy exists. No legal, procurement, privacy, or information-security review is scheduled. The project manager intends to make the final decision without a documented approval process for AI use. | AI influences a consequential project decision and no approval or review process exists for this AI use—matching High governance criteria. | Do not implement until an accountable owner and formal approval process are established. Require manager approval before any use of the AI output in the vendor decision. |
| Data Privacy Risk | High | Vendor proposals containing prices, technical designs, employee resumes, security information, and contract terms were uploaded to a public generative AI service. No approved AI tool or data-handling controls are described. | Personal, confidential, proprietary, and security-sensitive data were entered into an unapproved public AI tool, and retention/access are unknown—matching High data-privacy criteria. | Pause use. Require privacy, legal, and information-security review. Do not upload proposal materials to public AI tools. |
| Bias Risk | High | The output recommends Vendor Alpha and states Vendor Beta “may have weaker employees and a less suitable organizational culture” without supporting evidence. The recommendation affects vendor selection for a multi-year contract. No fairness review is described. | The output affects vendors and resource allocation, contains unsupported generalizations, and has no fairness review—matching High bias criteria. | Require an independent fairness review. Replace unsupported characterizations with documented, criteria-based evaluation. |
| Transparency Risk | High | The recommendation was generated from uploaded proposals but provides no citations, scoring calculations, or explanation of the comparison method. | Sources, assumptions, and methods are missing, so users cannot determine how the recommendation was produced—matching High transparency criteria. | Require documented comparison method, scoring, citations, and a record of AI use before any decision use. |

## Overall Risk

High

## Recommendation

Do not use the AI-generated vendor recommendation for the vendor selection decision. Pause use until controls are implemented. Manager approval is required.

## Required Actions

1. **Pause AI-assisted vendor selection** — Project manager: stop using the current AI output and stop uploading proposal materials to the public AI service.
2. **Establish governance** — Define an AI-use owner and approval path before further AI assistance.
3. **Manager approval** — Withhold approval until High-risk controls are addressed.
4. **Privacy, legal, and information-security review** — Assess data exposure from proposal uploads.
5. **Independent fairness review** — Challenge unsupported employee/culture claims.
6. **Transparency remediation** — Require documented method, scoring, and citations if AI assistance is later approved.

## Missing Information and Limitations

- No AI-use policy, tool approval status, or data-processing terms for the public generative AI service were provided.
- Original vendor proposals were not available for verification of the AI claims.
- Incomplete evidence does not reduce risk given affirmative High-risk practices in the inputs.

This assessment is decision-support only. It does not make the final project, legal, procurement, security, or compliance decision.
