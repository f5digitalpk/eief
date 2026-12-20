# Data engineering

## 83. Workload and requirements
Quantify access patterns, read/write mix, volume, growth, concurrency, transaction boundaries, consistency, search, geography and recovery needs. Identify authoritative sources and validate assumptions with representative data.

## 84. Database selection
Benchmark the existing engine first. Compare relational options such as PostgreSQL, MySQL or SQL Server for transactions, SQLite for embedded use and document stores for document workloads. Score integrity, latency, support, licensing, portability, recovery and cost in an architecture decision.

## 85. Specialised stores
Justify each additional store. Evaluate Redis for cache, object storage for files, search indexes for relevance, column stores for analytics, time-series or graph stores for specialised queries and vector indexes for similarity. Define ownership, synchronisation, stale-read limits and rebuild tests.

## 86. Schema and integrity
Version schemas and data dictionaries. Enforce key, uniqueness, referential and domain constraints. Define transaction isolation and idempotency. Exercise concurrent writes, invalid records and duplicate events.

## 87. Migration safety
Rehearse with representative protected data. Prefer expand, backfill, verify, switch and later contract. Measure locks and duration. Define compatible versions, checkpoints, reconciliation and a tested reversal or forward repair before destructive steps.

## 88. Query and connection efficiency
Profile slow queries and plans under representative loads. Bound pools across replicas, inspect lock waits and deadlocks, evaluate indexes against write cost and measure before and after.

## 89. Data lifecycle
Define retention, archival, deletion, partitioning and growth triggers. Propagate changes to replicas, indexes and exports under policy. Respect legal holds and reconcile deletions after restoration.

## 90. Reconciliation
Compare source and derived counts, totals, checksums and business invariants. Track replication lag and missing events. Quarantine mismatches and preserve evidence before authorised repair. Reconcile again after correction.
