# Checklist traceability

## 153. Source-order evidence map
Use the normalised summaries below with §§141–152. The owner column suggests a role. Confirm local assignment. The first ID is the supplied row position, the second links repeated rows to the first matching request. Preserve separate samples when scope or period differs. Do not count repeats as extra coverage.

| Row | Canonical | Supplied request and labels | Owner | Development check or evidence to review |
|---|---|---|---|---|
| V001 | V001 | Physical security policy and procedures S2 A1 | Facilities | Map hosting locations to access controls and dated policy. |
| V002 | V002 | Authentication policy and procedures S2 A2 | IAM | Bind authentication tests to the current approved settings. |
| V003 | V003 | Acceptable use policy and procedures S1 | HR | Record policy version and controlled acknowledgement workflow. |
| V004 | V004 | Information security policy and procedures S1 A1 | Security | Link security requirements to the approved policy revision. |
| V005 | V005 | Disciplinary and sanctions policy and procedure S2 A2 | HR | Restrict case access and retain only the policy reference here. |
| V006 | V006 | Mobile device policy and configuration standards S2 A2 | IT | Compare managed device baseline and access conditions to policy. |
| V007 | V007 | Encryption policy and procedures S2 A2 | Security | Review approved storage and transport configuration against policy. |
| V008 | V008 | Firewall and router configuration policy and procedures A2 | Network | Trace allowed flows to reviewed change records. |
| V009 | V009 | Continuity, DR and contingency policies S1 A1 | Operations | Map critical journeys to service recovery plans. |
| V010 | V010 | Backup policy and procedures S2 A2 | Operations | Compare scheduled coverage and retention to approved objectives. |
| V011 | V011 | Removable media policy and procedures S2 A2 | IT | Document media restrictions and exception approval. |
| V012 | V012 | Incident response policy and procedures S1 A1 | Security | Verify severity routing and exercise record. |
| V013 | V013 | Data classification policy and procedures S2 A2 | Privacy | Map each field to classification and handling rules. |
| V014 | V014 | Training policy and procedures S1 A2 | HR | Link role-specific training requirements to completion records. |
| V015 | V015 | Risk assessment policy and procedures S1 A1 | Security | Record change risk assessment and mitigation owner. |
| V016 | V016 | Data retention and disposal policy and procedures S2 A1 | Privacy | Test retention expiry and hold exclusions on fixtures. |
| V017 | V017 | External privacy notice S2 A1 | Privacy | Check published notice version and availability before collection. |
| V018 | V018 | Internal and external scan report samples at defined frequency S2 A1 | Security | Index approved report dates, coverage gaps, findings and remediation links. |
| V019 | V019 | Latest penetration test reports S2 A2 | Security | Verify report scope and revision, map findings to regression and independent retest. |
| V020 | V020 | Vendor contract, SLA or service template S2 A2 | Procurement | Reference reviewed supplier security terms and version. |
| V021 | V021 | Customer contract, SLA or service template S2 A2 | Legal | Trace service obligations to acceptance checks. |
| V022 | V022 | All customers during review period | Business | Reconcile restricted period population to service records. |
| V023 | V023 | All in-scope vendors and contractors during review period | Procurement | Reconcile suppliers and subprocessors including ended engagements. |
| V024 | V024 | Network diagrams including production and workstation firewalls S2 A1 | Network | Reconcile diagram revision with approved trust boundaries. |
| V025 | V025 | Central time server NTP configurations S2 | Operations | Verify time source and clock synchronisation evidence. |
| V026 | V026 | New software hardening modifications S2 | Engineering | Compare secure configuration before and after change with tests. |
| V027 | V027 | At-rest encryption including backups and removable media S2 A2 | Security | Check coverage by storage class with redacted configuration evidence. |
| V028 | V028 | Firewall ruleset S2 A2 | Network | Review intended flows, ownership, expiry and approval. |
| V029 | V029 | Security within project management for every project type S2 | PM | Link risks, acceptance tests and review evidence to project tickets. |
| V030 | V030 | IDS/IPS configuration, notification and sample alert S2 A1 | Security | Verify redacted settings and delivery of an approved test alert. |
| V031 | V031 | A.7.5.4 PII disclosures to third parties | Privacy | Reconcile disclosure log with recipient, purpose and approval. |
| V032 | V032 | A.7.5.3 Inbound and outbound PII transfers | Privacy | Trace direction, recipient, date and data category. |
| V033 | V033 | A.7.5.2 PII transfer countries | Privacy | Map possible processing and backup destinations to approved inventory. |
| V034 | V034 | A.7.5.1 Basis for cross-jurisdiction PII transfer | Legal | Reference jurisdiction-specific assessment for each route. |
| V035 | V035 | A.7.4.9 Authorised access to transmitted PII | Engineering | Test recipient authorisation and protected transport with fixtures. |
| V036 | V036 | A.7.4.8 PII disposal | Privacy | Verify approved disposal records and downstream reconciliation. |
| V037 | V037 | A.7.4.7 PII retention schedules and process | Privacy | Map each store to retention trigger, expiry and hold. |
| V038 | V038 | A.7.4.6 Periodic temporary file cleanup checks | Engineering | Test cleanup after success, failure and cancellation. Check dated samples. |
| V039 | V039 | A.7.4.5 End-of-processing deletion or de-identification | Engineering | Verify lifecycle completion in primary and derived records. |
| V040 | V040 | A.7.4.4 Data minimisation objectives | Privacy | Justify every collected field and remove needless collection through review. |
| V041 | V041 | A.7.4.3 PII accuracy for purpose | Engineering | Test validation, correction and propagation of updates. |
| V042 | V042 | A.7.4.2 Policy disclosing PII processing | Privacy | Reconcile notice and policy with actual processing flows. |
| V043 | V043 | A.7.4.1 Indirect PII collection through logs | Engineering | Assert synthetic personal markers are absent from diagnostics. |
| V044 | V044 | A.7.3.10 Constraints on fully automated processing | Legal | Document applicable restrictions and test required human review. |
| V045 | V045 | A.7.3.9 PII principal request policy | Privacy | Verify intake, identity checks, assignment and response records. |
| V046 | V046 | A.7.3.8 Copy of processed PII on request | Engineering | Test scoped export and secure delivery to verified requester. |
| V047 | V047 | A.7.3.7 Third-party sharing policy | Privacy | Map allowable fields and recipients to disclosure approvals. |
| V048 | V048 | A.7.3.6 Access, correction and erasure obligations | Engineering | Test request lifecycle and approved exceptions with synthetic accounts. |
| V049 | V049 | A.7.3.5 Objection to processing | Engineering | Verify submission, acknowledgement and permitted processing changes. |
| V050 | V050 | A.7.3.4 Consent modification or withdrawal | Engineering | Check versioned history and suppression of affected future processing. |
| V051 | V051 | A.7.3.3 Accessible information and timing evidence | Product | Verify accessible notice display and record delivery version and time. |
| V052 | V052 | A.7.3.2 Required information and timing | Privacy | Map notice requirements to delivery triggers and deadlines. |
| V053 | V053 | A.7.3.1 Obligations, fulfilment evidence and current contact | Legal | Maintain requirements register with accountable contact and evidence. |
| V054 | V054 | A.7.2.8 PII processing inventory | Privacy | Maintain purposes, fields, systems, recipients, owners and retention. |
| V055 | V055 | A.7.2.7 Joint processing roles and contract | Legal | Map shared responsibilities to signed agreement and escalation owner. |
| V056 | V056 | A.7.2.6 Processor contracts under Annex B | Legal | Verify each applicable processor contract against approved terms. |
| V057 | V057 | A.7.2.5 DPIA or privacy impact assessment | Privacy | Record assessment decision, risks, mitigation and residual approval. |
| V058 | V058 | A.7.2.4 Recorded consent and signed evidence | Privacy | Verify consent record links to the agreed form and version. |
| V059 | V059 | A.7.2.3 Consent process and template | Privacy | Review consent interface and approved agreement template. |
| V060 | V060 | A.7.2.2 Relevant legal and regulatory requirements | Legal | Map applicable obligations to fulfilment evidence and review dates. |
| V061 | V061 | A.7.2.1 Purpose and scope of PII processing | Privacy | Link data collection and processing to documented purposes. |
| V062 | V062 | B.8.5.8 Subcontractor change notices and auditor sample | Legal | Reference contract terms, notification history and auditor-selected sample. |
| V063 | V063 | B.8.5.7 Customer agreement to subcontracting and auditor sample | Legal | Check approval before enabling processor access and reference sampled contract. |
| V064 | V064 | B.8.5.6 Prior disclosure of subcontractor use | Procurement | Compare disclosure timestamp with first processing date. |
| V065 | V065 | B.8.5.5 Nonbinding disclosure requests [partial] | Legal | Route to authorised rejection or customer consultation. Verify agreement. |
| V066 | V066 | B.8.5.4 Binding disclosure notices and prior-year PII incidents | Legal | Review notification terms and restricted incident population with counsel. |
| V067 | V067 | B.8.5.3 Third-party disclosures including authorities | Privacy | Verify decision, recipient, date and lawful approval record. |
| V068 | V068 | B.8.5.2 Permitted transfer countries | Privacy | Compare approved location list with actual data routes. |
| V069 | V069 | B.8.5.1 Customer change notices and objection or termination [partial] | Legal | Map notification and response windows to change workflow. |
| V070 | V070 | B.8.4.3 Network transmission design example | Engineering | Provide a reviewed data flow and protected transport test result. |
| V071 | V071 | B.8.4.2 Secure return, transfer or disposal policy [partial] | Privacy | Link approved exit procedure and redacted settings to rehearsal results. |
| V072 | V072 | B.8.4.1 Destruction of temporary processing files [partial] | Operations | Verify cleanup configuration and execution records across storage locations. |
| V073 | V073 | B.8.3.1 Assistance with customer PII obligations [partial] | Legal | Trace contract clauses to correction and deletion support tests. |
| V074 | V074 | B.8.2.6 Processor compliance evidence | Privacy | Map customer agreement and policy obligations to operating evidence. |
| V075 | V075 | B.8.2.5 Audit assistance commitment | Legal | Verify agreed audit cooperation terms and evidence request workflow. |
| V076 | V076 | B.8.2.4 Communication of processing restrictions [partial] | Legal | Reference reviewed restrictions and applicable communication samples. |
| V077 | V077 | B.8.2.3 Marketing or advertising restrictions | Engineering | Test that secondary use remains blocked without required authorisation. |
| V078 | V078 | B.8.2.2 Processing under agreed instructions | Privacy | Trace enabled processing to current customer instructions. |
| V079 | V079 | B.8.2.1 Processor role agreement template | Legal | Verify approved agreement defines processing responsibilities. |
| V080 | V080 | Network monitoring screenshots, performance, capacity, threats and unusual activity [partial] | Operations | Reference restricted dashboard samples and alert ownership. |
| V081 | V081 | Application audit settings and recent extract S2 A2 | Engineering | Test required events, redaction and restricted access. Reference recent sample. |
| V082 | V082 | Database audit settings and recent extract S2 A2 | DBA | Verify audit configuration and recent redacted event. |
| V083 | V083 | Latest independent audit reports S2 A2 | Security | Record scope, period, unresolved findings and follow-up. |
| V084 | V084 | Organisation chart, reporting and authority revision history S2 A1 | HR | Verify named decision owners against current chart. |
| V085 | V085 | Security group or professional association communications S2 | Security | Reference dated communications and resulting review actions. |
| V086 | V086 | Job descriptions and employee communication [partial] | HR | Verify relevant responsibilities and communication evidence. |
| V087 | V087 | Incident ticket response SLA chart S2 | Support | Compare priority thresholds to dated response samples. |
| V088 | V088 | Security event storage screenshot and retention settings S2 | Security | Confirm ticket location and retention configuration. |
| V089 | V089 | All reported incidents during review period | Security | Reconcile incident register to ticket sources, including closed cases. |
| V090 | V090 | Authority contacts and incident communications S2 | Security | Verify restricted escalation directory and applicable communication records. |
| V091 | V091 | Terminated employees during review period | HR | Reconcile departures to account, session and badge revocation. |
| V092 | V092 | New hires during review period | HR | Match onboarding approvals, training and assigned access. |
| V093 | V093 | Current employees during review period | HR | Reconcile active roster with identity records. |
| V094 | V094 | Disposal vendor contract and latest attestation S2 A1 | Procurement | Check service scope and latest disposal assurance. |
| V095 | V095 | All data disposals during review period | Privacy | Reconcile register to approved disposal evidence. |
| V096 | V096 | Outsourced developers, software and contracts S2 | Procurement | Link supplier obligations to access and software inventories. |
| V097 | V097 | Users able to develop or build changes S2 A1 | Engineering | Review source and build permissions against approved roles. |
| V098 | V098 | Separate development, QA and production S2 A2 | Platform | Verify separate identities, secrets, storage and deployment permissions. |
| V099 | V099 | Security measures for development, testing and production S2 | Platform | Compare environment baselines and access boundaries. |
| V100 | V100 | Database pre-write sanity checks and malformed transaction errors S2 | Engineering | Test invalid and incomplete fixtures, atomic rollback and safe errors. |
| V101 | V101 | Server inventory with function, environment and application S2 | Operations | Reconcile inventory to authorised deployment records. |
| V102 | V102 | New systems and upgrades during review period | PM | Trace each introduction to risk review and acceptance. |
| V103 | V103 | All system changes during review period | PM | Reconcile change register to build and deployment evidence. |
| V104 | V104 | Test scripts, dummy data or production obfuscation S2 | QA | Use synthetic fixtures by default and verify approved masking before exceptional use. |
| V105 | V105 | Fire suppression maintenance and tests S2 A2 | Facilities | Sample reports against required frequency and corrective actions. |
| V106 | V106 | HVAC maintenance and tests S2 A2 | Facilities | Sample dated service and test reports against schedule. |
| V107 | V107 | Generator maintenance and tests S2 A2 | Facilities | Sample service and load test reports against schedule. |
| V108 | V108 | UPS maintenance and tests S2 A2 | Facilities | Check scheduled service and test results. |
| V109 | V109 | Environmental thresholds, recipients and alert S2 A2 | Facilities | Check temperature, humidity and dew point settings with notification evidence. |
| V110 | V110 | Critical database backup settings, recipients and alert S2 A1 | DBA | Reconcile protected databases and verify alert delivery plus separate restore results. |
| V111 | V111 | Production redundancy configurations S2 | Operations | Review failure domains and evidence of tested continuity. |
| V112 | V112 | Annual capacity forecast or real-time balancing S2 A1 | Operations | Review forecast assumptions or measured balancing evidence. |
| V113 | V113 | Latest BCP or disaster recovery exercise and corrective plans S2 A1 | Operations | Compare measured recovery to targets and track open actions. |
| V114 | V107 | Generator maintenance and tests S2 A2 | Facilities | Sample service and load test reports against schedule. |
| V115 | V115 | Power equipment and cabling protection S2 | Facilities | Reference physical inspection or applicable provider assurance. |
| V116 | V116 | Approved transport of media and equipment S2 | IT | Review movement logs, custody and management approvals. |
| V117 | V117 | Off-site assets including laptops, backups and remote servers S2 | IT | Reconcile inventory and applicable protection settings. |
| V118 | V118 | Physical access list with approvals and revision history S2 | Facilities | Review access roster changes and authorisations. |
| V119 | V119 | Remote access or application authentication mechanisms and certificates S2 | IAM | Reference sanitised settings or certificate metadata without private keys. |
| V120 | V120 | Badge system administrators S2 A2 | Facilities | Reconcile privileged operators to current approval. |
| V121 | V121 | Signed key custodian acknowledgements S2 | Security | Verify signed forms in controlled storage. |
| V122 | V122 | Periodic network, app, database and badge access reviews S2 A1 | IAM | Sample all four domains at approved frequency and track revocations. |
| V123 | V123 | Badge users and zone assignments S2 A2 | Facilities | Match zone permissions to approved duties. |
| V124 | V124 | Application authentication settings S2 A2 | IAM | Compare application configuration and test policy enforcement. |
| V125 | V125 | Database authentication settings S2 A2 | DBA | Verify service and human authentication policy separately. |
| V126 | V126 | Operating system authentication settings S2 A2 | IT | Compare managed host settings to approved baseline. |
| V127 | V127 | Network authentication settings S2 A2 | Network | Review administrative and user access settings. |
| V128 | V128 | Privileged utility access rights S2 | IT | Review override-capable tools, approvals and logged use. |
| V129 | V129 | Application users, roles and permissions S2 A2 | IAM | Compare effective permissions to business roles and tenant scope. |
| V130 | V130 | Database users, roles and permissions S2 A2 | DBA | Review direct, inherited and service grants. |
| V131 | V131 | Operating system users, roles and permissions S2 A2 | IT | Reconcile local and directory privileges. |
| V132 | V132 | Network users, roles and permissions S2 A2 | Network | Verify approved network entitlements. |
| V133 | V133 | Remote access encryption, timeouts and MFA S2 | IAM | Verify configuration and synthetic session expiry. |
| V134 | V134 | Application account lockout settings S2 A2 | IAM | Check approved limits and recovery in isolated tests. |
| V135 | V135 | Database account lockout settings S2 A2 | DBA | Review configured controls and service continuity implications. |
| V136 | V136 | Application administrator roles and permissions S2 A2 | IAM | Verify privileged role owner, approval and review date. |
| V137 | V137 | Database administrator roles and permissions S2 A2 | DBA | Review elevated grants and separation of duties. |
| V138 | V138 | Operating system administrator roles and permissions S2 A2 | IT | Review privileged groups and expiry. |
| V139 | V139 | Network administrator roles and permissions S2 A2 | Network | Review device administration scope and revocation. |
| V140 | V140 | Teleworking and remote access policy S2 | IT | Check remote work controls against documented objectives. |
| V141 | V002 | Authentication policy and procedures S2 A2 | IAM | Bind authentication tests to the current approved settings. |
| V142 | V006 | Mobile device policy and configuration standards S2 A2 | IT | Compare managed device baseline and access conditions to policy. |
| V143 | V005 | Disciplinary and sanctions policy and procedure S2 A2 | HR | Restrict case access and retain only the policy reference here. |
| V144 | V144 | Cardholder data DEK and KEK management policy S2 | Security | Where applicable verify separated key roles, custody, rotation and recovery evidence. |
| V145 | V008 | Firewall and router configuration policy and procedures A2 | Network | Trace allowed flows to reviewed change records. |
| V146 | V011 | Removable media policy and procedures S2 A2 | IT | Document media restrictions and exception approval. |
| V147 | V147 | Hardware sanitisation policy | IT | Reference approved methods and disposal verification. |
| V148 | V013 | Data classification policy and procedures S2 A2 | Privacy | Map each field to classification and handling rules. |
| V149 | V149 | Change management policy and procedures S2 A1 | PM | Link approvals, tests and recovery plans to changes. |
| V150 | V150 | Asset handling procedure S2 | IT | Review classification-based access and removable storage logs. |
| V151 | V151 | HR policy and information labelling procedure with examples S2 A2 [combined] | HR | Confirm boundaries of merged wording and request dated policy and label samples. |
| V152 | V152 | Data handling and protection policy | Privacy | Map data flows to approved handling rules. |
| V153 | V017 | External privacy notice S2 A1 | Privacy | Check published notice version and availability before collection. |
| V154 | V007 | Encryption policy and procedures S2 A2 | Security | Review approved storage and transport configuration against policy. |
| V155 | V155 | Employee handbook | HR | Reference current handbook and distribution record. |
| V156 | V156 | Security logging policy | Security | Map event sources to retention, redaction and access rules. |
| V157 | V001 | Physical security policy and procedures S2 A1 | Facilities | Map hosting locations to access controls and dated policy. |
| V158 | V158 | Secure development lifecycle | Engineering | Trace requirements to code, CI, review and release evidence. |
| V159 | V159 | Vulnerability management policy and mitigation process | Security | Verify triage, deadlines, approved exceptions and closure retests. |
| V160 | V160 | Security specifications for systems and internal software S2 | Engineering | Version and date security requirements and link negative tests. |
| V161 | V161 | Security interest group subscription | Security | Confirm membership evidence and responsible contact. |
| V162 | V162 | Public endpoint inventory for authorised assessment | Security | Reference restricted approved asset inventory and owner. Never publish targets here. |
| V163 | V163 | Company overview, location, workforce size and products | Business | Provide approved aggregate scope statement for the review period. |
| V164 | V164 | Central password vault | IT | Verify managed vault coverage and access reviews without collecting secrets. |
| V165 | V165 | Next-generation firewall with IDS/IPS | Network | Confirm actual enabled functions and alert evidence. |
| V166 | V166 | File integrity monitoring | Operations | Verify monitored scope, trusted baseline and sample alert. |
| V167 | V167 | Annual security awareness training | HR | Review annual completion and overdue follow-up. |
| V168 | V168 | Shareable network diagram | Network | Verify classification, redaction and recipient approval before sharing. |
| V169 | V169 | Vulnerability scanning programme | Security | Check approved frequency, coverage, latest reports and overdue actions. |
| V170 | V170 | Data centre providers | Procurement | Map hosting providers to services, locations and responsibility boundaries. |
