# Engineering review — baseline

Static inventory of the default branch and the three level branches on 2026-12-17. The baseline default branch contained only README.md; the existing labs remain intact. This is a preliminary engineering assessment, not a security certification or execution result.

| Branch | Tracked files | Implementation evidence | Gap |
| --- | ---: | --- | --- |
| junior | 7 | CRM — PostgreSQL schema, CSV import and sales reports | PostgreSQL required; no automated schema/report validation in branch. |
| semi-senior | 8 | Log performance — partitioning, indexes, EXPLAIN and replication notes | No measured before/after plan or verified replica state. |
| senior | 8 | Migration and sharding — Oracle-to-Aurora runbook, validation SQL and Citus examples | Runbook only; no proven zero-downtime cutover or multi-region/sharded deployment. |

## Baseline rubric (provisional, not a candidate score)

| Criterion | Earned | Maximum |
| --- | ---: | ---: |
| Technical accuracy | 16 | 25 |
| Depth and complexity | 13 | 20 |
| Runnable implementations (static evidence only) | 8 | 20 |
| Code quality | 6 | 10 |
| Documentation | 8 | 10 |
| Automated checks present | 0 | 10 |
| Presentation | 2 | 5 |
| Total | 53 | 100 |

Credit is limited to repository artifacts; no integration, external service, scale or deployment execution was verified. Zero automated-check credit means no meaningful executable test suite found in the baseline branch inventory. Scores are a subjective prioritization aid, not measured proficiency.

## Proposed iteration

Run migration rehearsals with source/target checksums, rollback criteria and repeatable PostgreSQL integration tests.

Acceptance: documented fixtures, deterministic positive and negative assertions, failure semantics, explicit environmental limitations, and independently inspectable test results. The new portable lab is an initial bounded improvement; earlier branches still require individual integration and security validation.
