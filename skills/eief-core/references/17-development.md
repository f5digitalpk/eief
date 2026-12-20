# Preventive development controls

## 141. Scope and evidence ownership
Use the adjacent V001–V170 register (§152). For adoption, classify every canonical request as applicable, pending or excluded with approved rationale. For a change, select impacted rows and dependencies. Record system, review period, actor, owner, source version and expected proof. Treat S1, S2, A1, A2 and A.7/B.8 as supplied labels without inferring severity or certification. Confirm partial text before closing it.

## 142. Design and backlog
For every project type link V004, V015, V029, V149, V158 and V160 to an owner, dated specification, data-flow diagram, misuse case and measurable acceptance test. For a new field record purpose, sensitivity, recipients, retention and deletion before adding it. Route legal basis and impact assessment decisions to the designated reviewer.

## 143. Identity and access
For V002, V097–099 and V119–140 derive a role × action × tenant matrix. Test authorised access, denied access, revocation and session expiry in isolated fixtures. Check server-side object and field rules on bulk edits, exports, search and background jobs. Require denied requests to leave data unchanged. Compare effective permissions to approved grants separately from code tests.

## 144. Transaction integrity
For V100 and V104 validate type, range, required fields and business invariants on the server. Use parameterised queries, constraints and atomic writes. Test a valid transaction, an incomplete request, a malformed value and an interrupted write. Assert expected status, unchanged state on rejection, safe diagnostics and no duplicate effect on reconciliation. Preserve sanitised test results and candidate identity.

## 145. Privacy by design
For V017 and V031–079 map each applicable purpose, recipient and jurisdiction to approved terms. Use synthetic fixtures to exercise notice versioning, consent changes, objection, correction, export and permitted erasure. Verify revoked processing stops where required and holds survive disposal. Check logs, temporary files, caches, indexes, backups and restored data. Obtain separate owner evidence for contracts, decisions and real requests.

## 146. Development environments and dependencies
For V026, V096–104, V158–160 and V164 separate dev, QA and production identities, secrets, storage and build permissions. Prefer fabricated fixtures. Verify approved masking before exceptional test data use. Require reviewed dependency and hardening changes, protected runners and least privilege. Block privileged execution for untrusted contributions.

## 147. Encryption and secrets
For V007, V027, V121, V144 and V164 verify secure transport, managed secret references and protection of each storage class. For applicable cardholder data refer DEK and KEK custody, separation and rotation to authorised custodians. Use dummy secrets in tests and verify diagnostic redaction. Never request live keys or raw credentials.

## 148. Detection and audit
For V025, V030, V080–082, V087–090, V156 and V165–166 specify actor, operation, resource reference, outcome, synchronised timestamp and correlation ID. Exercise successful and denied actions. Verify restricted access, retention, synthetic alert delivery and absence of secret or PII markers. Keep application, database and infrastructure evidence separate.

## 149. Pull request and CI
Attach affected IDs, acceptance tests, reviewer and candidate revision to the change. Run existing approved unit, integration, secret, dependency, static and configuration checks. For sensitive changes require applicable negative and isolation tests from §§143–148. Record skipped checks and failures explicitly. Block affected promotion when required evidence is missing. Never grant credentials to untrusted build steps. A document checker alone cannot satisfy this gate.

## 150. Assessment findings
For V018–019, V083, V159, V162 and V169 consume authorised reports through protected references. Map each finding to affected version, root cause, preventive change, regression test, remediation owner and independent retest. Preserve the original result. Route external assessment scope to authorised security staff. This skill does not discover targets, scan endpoints or conduct penetration tests.

## 151. Release and organisational assurance
For V001–030, V080–097, V101–123 and V140–170 route evidence to the responsible team. Reconcile period populations and defined sampling cadence. For policies record revision date and approval. For provider-managed controls verify contract scope, current attestations and exceptions. Require actual restore results for recovery claims. Keep governance evidence separate from CI. A facilities item only affects release when governing policy makes it a dependency.

## 152. Evidence reconciliation
Read the evidence map in module 18 for the source-order map. Use the register tool or the template. Treat missing, outdated, inconsistent and incomplete evidence as open. Verify scope, review period, timestamp, artifact identity and reviewer independence before recording verified. Use opaque evidence IDs in project records. Store raw identities, network details, reports, agreements and extracts in access-controlled systems. Apply retention and redaction rules. Never infer compliance or certification from coverage counts.
