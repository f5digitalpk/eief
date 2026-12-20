# Verification and resilience

## 48. Change impact
Trace changed code, schema, configuration and dependencies to callers, user journeys, permission boundaries and data. Expand scope when impact is uncertain. Record the map with the candidate.

## 49. Regression selection
Run quick impacted checks early. Record included and omitted tests with rationale. Run all required full suites before their gates. Track flaky tests separately with owner, deadline and compensating coverage. Retain every failure.

## 50. Continuous security verification
Map controls to automated checks and independent review. Triage by exposure, reachability, exploitation evidence, sensitivity and impact. Link duplicates to original findings and require re-review after correction.

## 51. Verified release artifacts
Record the immutable artifact digest, source, builder, inputs, configuration and attestations. Verify them against the approved candidate at promotion. A rebuild or mismatch requires reassessment before promotion.

## 52. Observability
Capture sanitised logs, metrics and traces linked by request and deployment ID. Define baselines and user-visible service indicators. Test alerts with a controlled signal and verify receipt.

## 53. Incident detection
Classify business impact and severity, assign an incident lead and protect evidence. Contain within delegated authority. Track decisions, updates, recovery criteria and corrective actions with owners.

## 54. Disaster recovery verification
Exercise isolated restoration against agreed data loss and outage limits. Measure elapsed time and recovered transaction point. Validate identity, attachments, integrity and core workflows. Record gaps and retest.

## 55. Deployment and rollback
Define staging, pilot scope, observation window, thresholds, owner and recovery path. Verify schema compatibility. Halt promotion on breach. Execute only approved rollback or forward repair and verify service afterwards.
