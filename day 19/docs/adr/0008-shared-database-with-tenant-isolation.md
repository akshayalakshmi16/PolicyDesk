# ADR 8: Shared database with tenant isolation
Status: accepted

## Context
PolicyDesk serves multiple organisations (tenants) with a small engineering team and a low initial fixed budget. Every tenant stores documents, chunks, tickets, interactions, and audit entries.

## Options
Shared database with `tenant_id` filtering (and PostgreSQL Row Level Security later); one database file or instance per customer; separate cluster per customer.

## Decision
Use one shared database where every business table carries `tenant_id`, every query in `app/repo.py` filters by `tenant_id` before ranking, and `db/postgres/schema_rls.sql` adds database-enforced Row Level Security for the PostgreSQL step.

## Consequences
One schema to migrate, one backup schedule, and low fixed cost per customer—solving the cost and operational overhead of running separate databases per tenant. A missing `WHERE tenant_id = ?` clause in repository code could leak data across organisations, so strict repository boundaries, `test_one_organisation_never_sees_another`, `rls_test.sql`, and the golden-set `access_leaks == 0` gate are mandatory.

## Revisit when
A regulated enterprise customer contractually requires physical data isolation, dedicated encryption keys, or single-tenant residency in a separate region.
