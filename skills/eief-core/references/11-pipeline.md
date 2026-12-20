# CI/CD and DevSecOps

## 98. Source controls
Link assignment to a scoped branch and reviewed change. Protect release branches, require applicable checks and independent ownership for sensitive paths. Recheck the final integrated revision.

## 99. Pipeline identity
Use minimal job permissions and short-lived credentials with restricted issuer, audience and workload claims. Separate trusted deployment jobs from untrusted contributions. Isolate runners, caches and secrets. Review and pin workflow dependencies.

## 100. Fast feedback
Run format, lint, type, compile, unit, secret and dependency checks early. Parallelise independent checks. Report skipped, failed and unavailable checks separately. Fail closed on missing mandatory evidence.

## 101. Reproducible build
Lock toolchains and inputs. Build once in a clean controlled environment. Record digest, bill of materials, provenance and signatures as applicable. Verify the same artifact downstream and restrict publication rights.

## 102. Integration and contracts
Provision isolated test data and dependencies. Verify APIs, compatibility, migrations, error handling and event contracts. Preserve diagnostic evidence before cleanup and distinguish simulated integrations from live results.

## 103. Quality gates
Map each required security, functional, accessibility, visual, performance and independent review check to evidence for the candidate. Block promotion on an unmet gate. Record approved exceptions with expiry and scope.

## 104. Pipeline efficiency
Key caches by trusted inputs and environment. Balance shards using duration history. Cancel only safely superseded work. Measure queue delay, compute minutes and cache hit rate. Preserve frozen campaigns and release resources after jobs.

## 105. Environment promotion
Separate development, staging and production identities. Verify configuration drift, promotion approvals, artifact digest and migration readiness. Serialize conflicting deployments and prevent self-approval where required.

## 106. Post-deployment checks
Confirm deployed version, smoke tests, service health and business invariants. Compare with rollback thresholds during the agreed observation window. Reconcile incomplete jobs before retries and preserve deployment evidence.
