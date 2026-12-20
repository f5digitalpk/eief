# Cybersecurity

## 62. Secure design
Classify assets and map trust boundaries before design approval. Select applicable OWASP ASVS requirements, secure defaults and negative tests. Record residual risks and who may accept them.

## 63. Identity and access
Map roles and attributes to server-side permissions. Evaluate MFA, passkeys, SSO, recovery, expiring grants and session revocation. Verify joiner, role-change and departure cases including privileged access.

## 64. Application and API security
Enforce object, action and field permissions at every entry point. Validate schemas, bound requests, parameterise data access, encode outputs and protect browser sessions. Test rejected requests using synthetic fixtures.

## 65. Data protection
Classify public, internal, confidential, restricted and secret data. Define minimisation, transport and storage encryption, key custody, rotation and recovery. Verify handling across logs, temporary files, analytics and backups.

## 66. Tenant isolation
Derive tenant scope from verified identity. Enforce it in queries, jobs, storage, search, caches, reports, AI retrieval and restores. Test two synthetic tenants with overlapping IDs. Verify suggestions, counts and exports reveal no foreign records.

## 67. Infrastructure hardening
Inventory exposed services and supported versions. Apply relevant hardening baselines, segmentation, least privilege and configuration drift checks. Assign remediation owners and record approved exceptions.

## 68. Security monitoring
Log authentication, privilege changes, denied access and sensitive exports with actor, target, outcome and correlation ID. Restrict log access, redact sensitive content and verify alert delivery and retention.

## 69. Vulnerability lifecycle
Track affected versions, exploitability, actual exposure, severity, mitigation, owner and deadline. Give known exploitation appropriate priority. Require time-limited exceptions and independent closure evidence.

## 70. Privacy and compliance
Map collection purposes, jurisdictions, retention, access, transfers and deletion obligations. Include processors, indexes and backup restoration. Refer uncertain obligations to qualified reviewers. Avoid unsupported compliance claims.

## 71. Security incidents
Maintain contacts and playbooks for credential exposure, data loss and compromise. Preserve a timeline, isolate affected resources under authority, assess notification obligations, recover from trusted state and verify corrective actions.
