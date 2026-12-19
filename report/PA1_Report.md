# PA1. Problem Definition and Related Work

## Project proposal

**Project title:** AvatarAd Studio: a campaign-oriented digital-avatar advertising platform  
**Student:** Karina Anvarbekova  
**Supervisor:** To be confirmed  
**Target users:** students, marketers and content creators producing short advertising videos; a reviewer/client is a secondary stakeholder.

### Problem statement

Existing avatar-video platforms can generate individual videos, but campaign creators still need to manage audience variants, scripts, languages, brand settings, pronunciation, approval and artificial-presenter disclosure across separate steps. The project proposes a small campaign workspace that makes these decisions visible and traceable. The proposal does not claim that a new platform will outperform commercial tools in rendering quality or advertising results.

### Aim and objectives

The aim is to design and evaluate a web MVP for reusable advertising-video campaign variants. The measurable objectives are listed in [the charter](../docs/project-charter.md). They cover a domain model, a three-variant campaign workflow, a provider abstraction with mock rendering, validation, evaluation and defect-free demonstration.

### Expected outcomes and complexity

The outcome is a full-stack MVP with relational data, state transitions, validation, media-job abstraction and an evaluation. This is feasible within 150 hours because model training, marketplace features, payments and production rendering are excluded.

## Evidence of relevance

The supplied final article reports an anonymous survey with 119 records before checks and 116 retained records. Reusable templates received high importance ratings from 73 of 115 valid responses (63.5%). The article also compared Synthesia, HeyGen, D-ID and Colossyan using official documentation. These findings motivate the campaign-variant and template-oriented scope.

The evidence is exploratory: convenience sampling, unknown invitation reach, self-reported experience and official-page documentation limit generalisation. The supplied files do not contain the required 3–5 user discussions or a substantive client agreement. This is a submission blocker and is recorded explicitly in [the evidence register](../research/evidence-register.md); it must be closed with real, consented notes rather than invented evidence.

## Literature review

The literature connects virtual-avatar communication with product/context fit, perceived sincerity, trust, authenticity and risks of synthetic digital humans. Reviews of generative AI, personalised advertising and talking-head generation provide technical context but do not evaluate the proposed campaign workspace. The critical synthesis and 13-source table are in [the literature review](../research/literature-review.md). The key conclusion is that the project should test workflow hypotheses and keep claims narrower than the literature or survey can support.

## Existing-system comparison

Four relevant systems were compared against eight consistent criteria. Templates and translation are documented across all four. Brand tools and pronunciation support differ, while campaign-level variant traceability and review workflows were not verified in the reviewed pages. The comparison therefore identifies a workflow gap without claiming that the market lacks avatar-video functionality. See [the comparison table](../research/existing-system-comparison.md).

## Technology comparison

Four key decisions were evaluated: web framework, data storage, rendering integration and file storage. The baseline is Next.js + TypeScript, PostgreSQL, a provider adapter with deterministic mock rendering, and S3-compatible object storage. The choices follow from the 150-hour limit, the relational campaign/variant model and the need to test workflow without committing to vendor credentials or model training. See [the technology comparison](../research/technology-comparison.md).

## Scope and success criteria

The MVP includes campaign creation, three variants, audience/script/language/avatar fields, brand and pronunciation settings, disclosure metadata, review status and mock rendering. It excludes model training, payments, production infrastructure and claims about advertising performance. Eight measurable success criteria are defined in [scope and success criteria](../docs/scope-and-success-criteria.md).

## Repository evidence

The repository includes the charter, scope, literature table, system and technology comparisons, evidence register, user-discussion template and task board. Raw survey data and personal data are not committed.

## Conclusion

The problem is sufficiently concrete for a bounded engineering project: campaign variants are difficult to organise and review even though avatar-generation functions already exist. The proposed MVP is deliberately narrower than an avatar-generation platform. Its value must be tested through task completion, errors and review traceability. Before submission, the team must add verified user discussions or client agreement, confirm supervisor/team metadata, verify every reference URL/DOI and create the exact immutable `pa1` tag.
