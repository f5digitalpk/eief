# Backups and disaster recovery

## 107. Business impact
Rank services by business interruption and dependency. Agree maximum data loss (RPO) and restoration time (RTO) per service with accountable owners. Validate feasibility, budget and dependency recovery order.

## 108. Backup inventory
Map databases, files, configuration, infrastructure definitions, identity, certificates, DNS, release artifacts, evidence, programme state and external dependencies. Distinguish rebuildable indexes from irreplaceable data. Record protected key recovery separately.

## 109. Copy independence
Evaluate 3-2-1-1-0. Target three copies, two storage types, one offsite, one offline or suitably immutable and zero unresolved verification errors in the validated set. Separate administrative access, encrypt copies and test access recovery.

## 110. Schedule and retention
Derive full, incremental, snapshot and transaction log schedules from RPO and retention policy. Check continuity of log chains and point-in-time recovery where supported. Alert on missing, late or corrupt sets and assign an owner.

## 111. Disaster scenarios
Prepare playbooks for server, region, provider, identity or repository loss, ransomware, corruption, deletion, failed releases and migrations. Record triggers, contacts, authority, containment and alternative coordination channels.

## 112. Controlled restoration
Select a trusted recovery point, isolate restoration, validate keys and dependencies, then restore data and services in dependency order. Disable outbound side effects during drills. Reconcile access, attachments, balances and transactions before traffic returns.

## 113. Recovery exercises
Schedule isolated restore tests and scenario exercises based on risk. Measure actual outage and data loss against objectives. Capture errors, manual steps, remediation owners and retest dates. Backup completion alone cannot demonstrate recovery.

## 114. Continuity and failback
Document degraded service, communications, temporary ownership and return criteria. Fence conflicting writers, reconcile changes and obtain applicable cutover authority. Verify normal operation and renewed backup coverage after failback.
