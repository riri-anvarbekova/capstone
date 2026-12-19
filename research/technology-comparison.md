# Technology Comparison

The choices below are alternatives for the MVP, not claims that one technology is universally best.

## Decision 1 — Web application framework

| Alternative | Strengths | Risks | Decision |
|---|---|---|---|
| Next.js + TypeScript | Fast MVP, routing, typed domain model, easy deployment | Framework complexity | **Chosen baseline** |
| React + Vite + separate API | Simple front end and explicit API boundary | More setup and deployment pieces | Reasonable alternative |
| Django + server-rendered templates | Mature forms and admin | Different language/tooling from planned UI | Reasonable alternative |

Next.js + TypeScript follows from the need to deliver a coherent UI, typed validation and a small full-stack prototype within 150 hours.

## Decision 2 — Data storage

| Alternative | Strengths | Risks | Decision |
|---|---|---|---|
| PostgreSQL (managed or local) | Relational links fit campaigns and variants; strong constraints | Requires schema migrations | **Chosen baseline** |
| Firebase/Firestore | Fast setup and realtime features | Weaker relational modelling for this domain | Alternative |
| SQLite | Very fast local demo and simple backup | Less suitable for multi-user deployment | Alternative for development/tests |

PostgreSQL is chosen because the core requirement is traceable relationships and state transitions rather than realtime collaboration.

## Decision 3 — Rendering integration

| Alternative | Strengths | Risks | Decision |
|---|---|---|---|
| Provider adapter + deterministic mock | Testable, avoids secrets/costs, replaceable provider | Mock is not production video quality | **Chosen baseline** |
| Direct commercial API integration | Real output and closer to user workflow | Credentials, cost, rate limits and vendor lock-in | Optional later |
| Self-hosted open-source model | Control and reproducibility | Hardware, time and model-quality burden | Out of scope |

The provider adapter is required by the scope and by the evidence: the project evaluates campaign workflow, not a new generation model.

## Decision 4 — File storage

| Alternative | Strengths | Risks | Decision |
|---|---|---|---|
| S3-compatible object storage | Fits generated media and signed URLs | Configuration and cost | **Chosen deployment direction** |
| Local filesystem | Very simple for a demo | Not suitable for deployment or concurrency | Development fallback |
| Database blobs | One persistence surface | Poor fit for larger media | Rejected |

## Baseline stack

Next.js, TypeScript, PostgreSQL, an ORM or typed SQL layer, S3-compatible media storage, a provider adapter with a mock renderer, and automated unit/integration tests. The exact hosting service will be selected after checking free-tier limits and course constraints.
