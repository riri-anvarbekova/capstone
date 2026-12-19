# Scope and Success Criteria

## In scope

- Campaign creation and naming.
- Reusable campaign structure and variant creation.
- Audience, script, language and avatar fields.
- Brand kit fields for logo, colours and fonts.
- Pronunciation rules and editable script text.
- Explicit artificial-presenter disclosure field.
- Draft / in review / approved status.
- Deterministic mock video-render job and result status.
- Basic validation, persistence and test data.

## Out of scope

- Training an avatar or text-to-video model.
- Building a new speech, translation or lip-sync model.
- A marketplace of avatars.
- Payments, enterprise billing and team administration.
- Large-scale analytics or ad placement.
- A claim that the platform improves conversion, trust or production cost.
- Production-grade rendering infrastructure.

## Agreed MVP

One authenticated-or-local demo user can create one campaign, derive three audience/language variants, edit the script and pronunciation rules, attach a brand kit, submit a variant to review, approve it, and request a deterministic mock render. The UI must preserve the relationship between the base campaign and its variants.

## Verifiable success criteria

| ID | Criterion | Verification |
|---|---|---|
| SC-01 | A user can create and reopen a campaign without data loss. | Automated integration test and demo script. |
| SC-02 | A user can create at least three variants from one campaign. | Acceptance test. |
| SC-03 | Each variant stores audience, script, language, avatar and status. | Schema test and UI inspection. |
| SC-04 | Brand and pronunciation changes are visible before submission. | Acceptance test with screenshot evidence. |
| SC-05 | The review state prevents an unreviewed variant from being labelled approved. | Domain validation test. |
| SC-06 | A mock render returns a reproducible result and failure state. | Unit and integration tests. |
| SC-07 | At least 80% of evaluation participants complete the core flow without facilitator intervention. | Task evaluation log. |
| SC-08 | No high-severity defect remains open at final demonstration. | Issue checklist and test report. |

## Evidence gap to close

The supplied materials contain an aggregated survey of 116 retained records and an official-page comparison of four tools. They do not contain verified notes from 3–5 user discussions or a signed client agreement. Those items must be added to `research/user-discussions.md` before submission; no interviews or client statements should be invented.
