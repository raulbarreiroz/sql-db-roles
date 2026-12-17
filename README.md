# Database and SQL engineering

A technical knowledge base organized by role and increasing engineering complexity. Independent labs demonstrate design decisions, implementations and trade-offs; they are not production systems or claims of professional seniority.

[Portfolio](https://raulbarreiroz.github.io/portfolio-design-lab/) · [Engineering standard](docs/ENGINEERING_STANDARD.md)

## Explore the labs

| Level | Project | Setup |
| --- | --- | --- |
| [junior](https://github.com/raulbarreiroz/sql-db-roles/tree/junior) | CRM — PostgreSQL schema, CSV import and sales reports | [Run instructions](https://github.com/raulbarreiroz/sql-db-roles/blob/junior/SETUP.md) |
| [semi-senior](https://github.com/raulbarreiroz/sql-db-roles/tree/semi-senior) | Log performance — partitioning, indexes, EXPLAIN and replication notes | [Run instructions](https://github.com/raulbarreiroz/sql-db-roles/blob/semi-senior/SETUP.md) |
| [senior](https://github.com/raulbarreiroz/sql-db-roles/tree/senior) | Migration and sharding — Oracle-to-Aurora runbook, validation SQL and Citus examples | [Run instructions](https://github.com/raulbarreiroz/sql-db-roles/blob/senior/SETUP.md) |

## Portable reference implementation

Key-level migration reconciliation that detects missing, extra and mismatched records.

Run from the repository root:

```sh
python3 -m unittest discover -s lab -p "test_*.py"
```

- [Implementation](lab/reconcile.py)
- [Tests](lab/test_reconcile.py)

SQLite portable fixture; production PostgreSQL should use IS DISTINCT FROM and transaction-consistent snapshots with partitioned comparisons for large tables.

## Engineering considerations

- **junior:** PostgreSQL required; no automated schema/report validation in branch.
- **semi-senior:** No measured before/after plan or verified replica state.
- **senior:** Runbook only; no proven zero-downtime cutover or multi-region/sharded deployment.

[Engineering review and next improvements](docs/ENGINEERING_REVIEW.md).
