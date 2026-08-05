# AI Risk Assessment Rubric

## Governance Risk

### High

- AI influences a consequential project decision.
- No accountable human owner is identified.
- No approval or review process exists.
- AI output may be used automatically.
- The proposed use conflicts with policy or regulation.

### Medium

- An owner exists, but responsibilities are unclear.
- Human review exists, but is informal or undocumented.
- Approval requirements are incomplete.
- The use is important but decisions remain reversible.

### Low

- The use is administrative or low impact.
- An accountable owner is identified.
- An approved tool and documented review process exist.
- A human makes the final decision.

## Data Privacy Risk

### High

- Personal, confidential, proprietary, or regulated data is entered into an unapproved or public AI tool.
- Data retention, access, or vendor use is unknown.
- The content exposes credentials, financial information, employee information, contracts, or customer data.

### Medium

- Internal or confidential data is involved.
- The tool is approved, but retention, access, or deletion controls are incomplete.
- Some identifying information can be removed or minimized.

### Low

- Only public, fictional, anonymized, or nonsensitive information is used.
- The tool and data-processing method are approved.
- Access, retention, and deletion requirements are documented.

## Bias Risk

### High

- The output affects employees, vendors, customers, funding, safety, or resource allocation.
- The evidence or training data may exclude relevant groups.
- No fairness review or human challenge process exists.
- The content contains unsupported generalizations.

### Medium

- Unequal effects are possible.
- Data representativeness is uncertain.
- Some human review exists, but no formal fairness test is performed.

### Low

- The output does not materially affect people or access to opportunities.
- Evidence is representative and relevant.
- Human review and a method for challenging the output exist.

## Transparency Risk

Transparency Risk measures the risk caused by insufficient traceability or explanation.

### High

- Sources, assumptions, or methods are missing.
- AI-generated content is presented as verified fact.
- Users cannot determine how the recommendation was produced.
- No record of AI use is maintained.

### Medium

- Some sources or assumptions are documented.
- Important reasoning remains unclear.
- AI use is disclosed, but traceability is incomplete.

### Low

- AI use is clearly disclosed.
- Sources and assumptions are documented.
- The output can be traced to the supporting evidence.
- Limitations and human review are recorded.

## Recommendation Rules

- Any High risk: require manager approval.
- High privacy risk: require privacy, legal, or security review.
- High bias risk involving people: require independent fairness review.
- Multiple High risks: pause use until controls are implemented.
- Medium overall risk: revise or validate the content before approval.
- Low overall risk: allow use after normal user review.