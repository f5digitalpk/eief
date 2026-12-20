# EIEF — Enterprise Intelligent Engineering Framework

**Version 1.0.0 · AI-assisted software engineering governance, security assurance, and controlled automation**

> **EIEF helps teams plan, develop, verify, secure, operate, and deliver software with consistent engineering controls and traceable evidence.** It combines an AI-readable engineering skill (**EIEF Core**) with an optional executable companion (**EIEF Automation Engine**). It is intended for organizations running one or more software projects, including SaaS products, web applications, APIs, internal platforms, and other governed systems.

EIEF is a **standalone framework**. It contains its own methodology, operating instructions, control modules, reference templates, security evidence catalogue, automation utilities, tests, and documentation. You do **not** need another methodology or skill to understand its requirements.

[Install EIEF in your assistant](#3-install-and-use-eief-with-your-ai-assistant) · [Resume a project from a checkpoint](#resume-an-interrupted-rsvp-fix) · [Download the searchable manual](https://github.com/f5digitalpk/eief/raw/refs/heads/main/skills/eief-automation-engine/docs/How-to-Use-EIEF-Automation-Engine.html)

## At a glance

| Area | Included in EIEF 1.0 |
| --- | --- |
| Governance and delivery | Project intake, scope, requirements, responsibilities, decisions, risks, milestones, acceptance and handover |
| AI-assisted engineering | Task decomposition, bounded assignments, model selection, context efficiency, checkpoints and review coordination |
| Architecture and implementation | System design, APIs, data architecture, maintainability, secure coding and engineering practices |
| Application security | Secure development controls, privacy requirements, vulnerability and audit evidence mapping |
| Quality and release | Test plans, CI/CD expectations, reproducible results, independent assurance and release gates |
| Infrastructure and operations | Resource planning, monitoring, backups, recovery, continuity and operational handover |
| Evidence and compliance | **153 ordered control sections** across **18 modules**, plus **170 checklist entries** representing **160 distinct evidence subjects** |
| Optional execution | Local scheduler, security indicators, approved scanner adapters, evidence hashes, backups, advisory AI connectors and operations dashboard |

**Important distinction:** EIEF Core is an *instruction and governance skill*, not a running service. EIEF Automation Engine is software that performs specified operations **only after an operator installs and configures it**. Installing or asking an AI assistant to use EIEF does not, by itself, authorize system access, code changes, penetration testing, purchases, external communications or deployment.

## What does the EIEF skill actually do?

When an AI assistant has access to [EIEF Core](skills/eief-core/SKILL.md) and is asked to apply it to a software project, the skill directs the assistant to carry out the following workflow **within the tools and permissions actually available**:

1. **Understand the project.** Identify the product objective, stakeholders, approved requirements, target repository, current code revision, environment, outstanding work, risks and authorization boundaries.
2. **Establish a baseline.** Inspect available project documentation and implementation evidence, determine which EIEF controls apply, identify gaps and distinguish confirmed facts from assumptions.
3. **Plan a bounded engineering assignment.** Define the expected outcome, acceptance criteria, scope, owner, dependencies, risks, resources, test strategy and stop/escalation conditions.
4. **Coordinate implementation.** Guide or carry out authorized investigation, design, coding, data/API changes and documentation. Favor deterministic scripts for repetitive work and use AI reasoning only where it adds value.
5. **Apply security and privacy controls during development.** Map applicable requirements to preventive design choices, code safeguards, tests, vulnerability checks and named evidence owners. Record unresolved legal, organizational, or assessor obligations separately.
6. **Verify the exact candidate.** Match test results, security evidence, build configuration and reviewer findings to the intended Git revision and environment. Preserve failures and require revalidation after material changes.
7. **Coordinate independent assurance.** Request an appropriately independent reviewer where required. Separate the implementer's completion claim, reviewer assessment, qualification, product-owner acceptance and release authorization.
8. **Prepare release and operational readiness.** Confirm migration, monitoring, backups, restore tests, rollback, incident response, runbooks and handover requirements relevant to the project.
9. **Report decisions and hand over clearly.** Produce a traceable status with completed work, evidence, unresolved findings, blockers, approvers, and the next authorized action.

### Start small or resume a task

For a bug, ask the assistant to reproduce the symptom through a supported entry point, fix it and run a regression check. For a new application, ask for one runnable user journey before expanding the design. EIEF has nine starting profiles and checks for libraries, services, user interfaces, data pipelines and hardware-constrained systems. [Software delivery routes](skills/eief-core/references/task-routing.md)

From the root of this framework checkout, build a packet of just the controls needed for an assignment. This example adds transaction integrity and the malformed-transaction evidence row to the bug-fix profile.

```sh
python3 skills/eief-core/scripts/context.py packet --profile fix --sections 144 --rows V100 --max-bytes 4096
```

For work spanning sessions, keep a small checkpoint in approved private project storage. It records the goal, acceptance condition, source references, open holds, failures, live jobs and next action. The offline helper rejects a mismatched project, task or candidate, an expired review window, or a packet over budget. Supply the previous checkpoint to detect a missing hold, failure, job or open question. A successor still needs to check current access and live state. Markdown-only hosts can use the same fields and checks manually. [Checkpoint format](skills/eief-core/references/03-memory.md) · [Worked RSVP example](#resume-an-interrupted-rsvp-fix)

### What you can ask an EIEF-enabled assistant

- “Apply EIEF to this repository and identify the most important engineering and security gaps.”
- “Create an EIEF implementation assignment for a multi-tenant SaaS feature, including acceptance criteria and tests.”
- “Review this architecture for data isolation, authentication, resilience, performance and maintainability.”
- “Map this change to the applicable security controls and identify evidence we must collect.”
- “Prepare the CI/CD checks and release evidence required for this commit.”
- “Assess disaster-recovery readiness and propose a safe, isolated restore test.”
- “Generate a project handover that separates completed work from unresolved risks and pending approvals.”

The quality of the answer depends on the **source material, actual execution tools, connected services, reviewer availability, and project authority**. EIEF does not give an assistant hidden repository access, persistent background execution, autonomous decision rights or the ability to certify a system.

**For a project-wide adoption assessment**

> Use EIEF Core 1.0 as the engineering and assurance operating framework for this project. Inspect the actual repository, approved requirements and current Git commit before making claims. Assess architecture, security, data isolation, UI/UX, testing, CI/CD, performance and recovery controls as relevant. Produce prioritized gaps, a bounded implementation plan, required tests, evidence owners, independent-review requirements and decisions needing authorization. Make changes only within the tools and permissions actually available. Do not fabricate execution, approval or compliance evidence.

## EIEF Core: 18 engineering and assurance modules

The [skill entrypoint](skills/eief-core/SKILL.md) provides the operating rules and directs the assistant to reference the relevant modules. The numbered sections are a control catalogue: **select those applicable to the project's context and risk**, rather than treating every control as a task to execute on every interaction.

| Module | Sections | Purpose |
| --- | --- | --- |
| 01. Engineering governance baseline | 1–27 | Adoption, ownership, coordination, authorization, evidence, assurance and handover |
| 02. Governance and supply-chain risk | 28–34 | Risk decisions, authority checks, AI/agent safeguards and dependency trust |
| 03. Context and knowledge | 35–39 | Durable project knowledge, memory economy and context continuity |
| 04. Work execution | 40–47 | Jobs, task isolation, recovery, scheduling and provider coordination |
| 05. Verification and assurance | 48–55 | Tests, independent verification, candidate qualification and release resilience |
| 06. Continuous improvement | 56–61 | Metrics, improvement loops and controlled updates |
| 07. Security and privacy | 62–71 | Security architecture, identity, data protection and incident handling |
| 08. User experience | 72–82 | UX, accessibility, search, forms, grids and usability |
| 09. Data management | 83–90 | Databases, integrity, retention and migrations |
| 10. Performance and resources | 91–97 | Memory, CPU, capacity, efficiency and performance |
| 11. CI/CD and DevSecOps | 98–106 | Automated build, validation, security checks and delivery controls |
| 12. Recovery and continuity | 107–114 | Backup, restore, disaster recovery and business continuity |
| 13. Software architecture | 115–121 | Architecture choices, maintainability and system boundaries |
| 14. Programme delivery | 122–129 | Scope, planning, dependencies, milestones and acceptance |
| 15. Operations and support | 130–135 | Runbooks, monitoring, support and documentation |
| 16. Commercial and portability | 136–140 | Cost governance, portability and delivery readiness |
| 17. Secure development controls | 141–152 | Developer security practices, preventive controls and CI evidence |
| 18. Security evidence register | 153 | Traceability to the 170-entry security, privacy and organizational evidence catalogue |

The evidence catalogue is in [references/18-register.md](skills/eief-core/references/18-register.md). It identifies evidence subjects and proposed owners/checks; it does **not** prove compliance. A review of the 170 entries is not a penetration test, third-party audit or certification.

Supporting resources:

- [Engineering decision, evidence and handover templates](skills/eief-core/references/templates.md)
- [Local structural validator](skills/eief-core/scripts/check.py)
- [Security register initialization and validation](skills/eief-core/scripts/register.py)
- [Portable framework export](skills/eief-core/scripts/export.py)
- [Single-document reference](skills/portable/eief-core.md)

## EIEF Automation Engine: what runs, and what does not

[EIEF Automation Engine](skills/eief-automation-engine/README.md) is a Python 3.10+ companion for repeatable, auditable operations on an **authorized, trusted Git checkout**. It uses private, project-specific SQLite state outside the code checkout. It does not silently begin operating when the repository is cloned.

| Capability | Implemented behavior | Requirement or limitation |
| --- | --- | --- |
| Project baseline | Checks configured committed-file indicators and summarizes declared evidence-register status | Presence of files is not proof that controls work |
| Continuous scheduling | Persists recurring jobs, dependency relationships, candidate revisions and status; processes eligible tasks one at a time | A daemon or host service must be started; interrupted operations require reconciliation |
| Resource admission | Samples disk space, CPU/load and available host RAM where supported; holds new tasks at configured thresholds | Platform measurements vary; not a full infrastructure observability system |
| Built-in security indicators | Scans committed text for a limited set of private-key and token patterns | Not a comprehensive secret scanner or vulnerability assessment |
| Approved security adapters | Runs explicitly approved local scanners and a constrained HTTPS-header probe | Scanner installation, targets, authorization and coverage are external prerequisites |
| CI and release evidence | Runs toolkit tests, writes candidate-bound artifacts, hashes evidence and evaluates configured checks | Independent reviewer authenticity and application-level test coverage must be established separately |
| AI advisory integrations | Connectors for OpenAI, Claude, Gemini and DeepSeek; can send limited operational counts and store advisory responses | Disabled by default; requires credentials, approved provider/model and request/spending limits; AI output is never auto-executed |
| Engineering tasks | Runs operator-approved absolute-path command arrays and tracks results/dependencies | Not a general autonomous coding agent; no automatic merge or deployment |
| Application backups | SQLite backup with integrity verification; reviewed PostgreSQL, MySQL and SQL Server adapter support | External engines require clients, safe credentials and disposable restore infrastructure |
| Operational evidence | SQLite job history, Git commit association, policy digest, logs and artifact SHA-256 checksums | Local writable data is not independently tamper-resistant; maintain protected external retention |
| Alerts | Approved HTTPS webhook and SMTP-over-TLS notifications containing operational summaries | Destinations and secrets must be configured; uncertain external effects are not blindly retried |
| Dashboard and documentation | Read-only, loopback-bound live status dashboard; generated Markdown operational summaries | Dashboard is local; not a hosted multi-user management portal |
| Deployment templates | Windows PowerShell, Linux systemd and Docker examples | Templates are not deployed or activated by cloning the repository |

### Safe-by-default behavior

The [default automation configuration](skills/eief-automation-engine/automation.json) enables recurring **local** baseline assessment, resource monitoring, limited committed-code security indicators, status documentation and toolkit-state backups *when the operator starts the daemon*. The default configuration enables **zero** paid AI requests and grants **no external operation approvals**.

External commands, target probes, provider calls, database operations and notifications require explicit configuration and an unexpired approval record. This record is a local enforcement mechanism—not a substitute for organizational authorization, identity assurance or independent sign-off.

## Get started

### 1. Obtain the framework

Requirements for the engineering skill itself: an AI assistant that can load a directory-based skill or read the supplied Markdown files. EIEF Core can also be used manually as an engineering standard.

For the automation engine: **Python 3.10+**, **Git**, and an authorized repository checkout; additional dependencies are needed only for optional integrations.

```sh
git clone https://github.com/f5digitalpk/eief.git
cd eief
```

### 2. Validate the included framework and engine

```sh
python3 skills/eief-core/scripts/check.py
python3 -m unittest discover -s skills/eief-core/tests -v
python3 -m unittest discover -s skills/eief-automation-engine -p 'test_*.py' -v
```

These are local structural and regression checks. Passing them does not establish application security or production readiness.

### 3. Install and use EIEF with your AI assistant

For a skill upload, make a ZIP of the **committed EIEF Core directory**. Run this command in the root of a reviewed EIEF Git checkout. It writes `eief-core.zip` beside the checkout, with `eief-core/SKILL.md`, the references and the offline helpers inside. Choose a fresh output path if you already have a ZIP there.

```sh
git archive --format=zip --prefix=eief-core/ -o ../eief-core.zip HEAD:skills/eief-core
```

Without Git, download the repository ZIP from GitHub’s **Code** menu, extract it and compress only its `skills/eief-core` folder. Inspect the resulting archive for `eief-core/SKILL.md`.

For a chat or Gem, download the [portable Markdown reference](https://github.com/f5digitalpk/eief/raw/refs/heads/main/skills/portable/eief-core.md) or a smaller packet. These chat workflows need no engine, provider API key or running service. The optional local examples use Python 3.9+ and Git. If your Python 3 executable is `python3` or `py -3`, substitute it for `python`.

| Platform | Set up EIEF | Use it |
| --- | --- | --- |
| ChatGPT | In an eligible workspace open **Plugins → Skills → Add → Upload from your computer** and select the ZIP. Confirm EIEF Core appears under Installed after review. If Skills is unavailable and project uploads are allowed, create a Project, add the portable reference and put “Use EIEF Core for this project” in project instructions. | Start a chat with the installed skill, or inside that Project, and use the first-task prompt below. [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) |
| Claude | In Claude’s **Plugins → Add → Upload plugin**, upload the ZIP and verify the skill is enabled. In the Customize layout use **Customize → Skills → + → Create skill → Upload a skill**. Custom skills require code execution and workspace permission. | In a new Claude chat, ask for EIEF Core by name and supply the task. [Claude Help](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| Gemini | On the Gemini website open **Gems → New Gem**, name it **EIEF Core**, and set its instructions to use the attached EIEF reference and report the evidence for each result. Add the portable file under **Knowledge → Add files**, then save. | Open your saved Gem and give it the first-task prompt. Add project-specific context only to an authorised conversation. [Gemini Help](https://support.google.com/gemini/answer/15146780?hl=en) |
| DeepSeek | Start a chat and paste the output of the packet command below, or attach it as a text file if file input is available. This sets up EIEF for that conversation. | Send the first-task prompt in the same chat. For a new conversation, supply the current packet again. [DeepSeek Docs](https://api-docs.deepseek.com/guides/build_a_chatbot/) |

Generate a small packet from the EIEF checkout for a text-only chat:

```sh
python skills/eief-core/scripts/context.py packet --profile fix --max-bytes 4096
```

**First task**

> Use EIEF Core. A second RSVP request creates a duplicate registration. Select the starting profile, propose one regression test, and tell me what evidence would show the bug is fixed.

Look for the `fix` profile and a test that submits the same RSVP twice and checks that exactly one registration exists. An assistant without repository or test access can propose the check and identify it as unrun.

#### Resume an interrupted RSVP fix

The first engineer saved a checkpoint for `alumni-portal / rsvp-17`. Its acceptance condition is **two identical requests produce one registration**. Release hold `H-17` is open and import job `JOB-9` has an unknown outcome. Only local investigation and testing are authorised.

**First session.** Set `REV` to the full commit ID from the clean application checkout (`git rev-parse --verify HEAD`). Set `STATE` to an approved private directory outside Git. From the EIEF checkout create the draft:

```sh
python skills/eief-core/scripts/context.py draft "$STATE/first.json" --project alumni-portal --task rsvp-17 --revision "$REV"
```

Fill in the goal, acceptance condition, authority reference, next action, UTC review dates and both open records. Save this reviewed snapshot as `first.json`.

**Next session.** Recover the state directory, recheck the application revision and current permissions, and prepare `current.json` from the reviewed records. For this rehearsal, omit `JOB-9` from the proposed successor to see the check work. Run:

```sh
python skills/eief-core/scripts/context.py packet --profile handover --project alumni-portal --task rsvp-17 --revision "$REV" --checkpoint "$STATE/current.json" --previous "$STATE/first.json" --max-bytes 8192
```

If the successor omits `JOB-9`, the command exits with code 2 and emits no packet. After checking the source, carry the job forward with the same ID and kind if it is still open. Run the comparison again. A successful packet contains `H-17`, `JOB-9` and the four handover controls. Share only the approved contents with the next assistant.

> Use EIEF Core to resume alumni-portal / rsvp-17 from the attached packet. State the candidate, acceptance test, open IDs, and the next authorised step. Identify anything you cannot verify from the current sources.

The successor should keep release on hold, check the import’s outcome before any retry, and run or request the local duplicate-RSVP regression. The manual includes shell setup for Windows, macOS and Linux, completed example records and both outcomes. [Download the searchable HTML manual](https://github.com/f5digitalpk/eief/raw/refs/heads/main/skills/eief-automation-engine/docs/How-to-Use-EIEF-Automation-Engine.html) and open it in a browser. Search for **Resume a project**.

### 4. Optional: initialize the automation engine for a trusted project

Use a **private state directory outside the target project's Git checkout**, dedicated to that project. The following assumes you are at the root of a trusted project **which already contains** the engine under `skills/eief-automation-engine`. If your application stores the engine elsewhere, set `ENGINE` to its absolute directory instead. These instructions are examples, not commands that configure or run production services.

```sh
ENGINE="skills/eief-automation-engine"
STATE="$HOME/.eief/my-project"

python3 "$ENGINE/toolkit.py" --state "$STATE" init my-project
python3 "$ENGINE/automation.py" --state "$STATE" init

# Inspect one scheduling cycle:
python3 "$ENGINE/automation.py" --state "$STATE" tick

# To keep permitted local tasks running, start the daemon:
python3 "$ENGINE/automation.py" --state "$STATE" daemon --interval 15
```

Skip an initialization command if that component is already initialized for the project. The daemon runs in the foreground until stopped; continuous execution after logout/restart needs an approved host scheduler or service manager.

In a **second terminal**, from the same project root, with the same `ENGINE` and `STATE` variables:

```sh
python3 "$ENGINE/automation.py" --state "$STATE" status
python3 "$ENGINE/automation.py" --state "$STATE" serve
```

Then open **http://127.0.0.1:8765** on that computer. The live console is designed for local read-only visibility, not public Internet exposure.

For optional integrations, use the [standalone searchable HTML operations manual](skills/eief-automation-engine/docs/How-to-Use-EIEF-Automation-Engine.html) and the [configuration example](skills/eief-automation-engine/docs/configuration-example.json).

### 5. GitHub Actions

The repository includes an [opt-in GitHub Actions workflow](.github/workflows/eief-engine.yml) for framework-engine regression checks and limited secret indicators. It is configured for **manual dispatch**. These checks alone do not establish an application-level release gate. Configure protected CI/CD, application testing, reviewer approval and branch policies separately.

## How EIEF fits into an engineering lifecycle

```text
Approved project and requirements
             |
             v
EIEF Core: project baseline and relevant control selection
             |
             v
Engineering assignment: owners, scope, architecture and acceptance tests
             |
             v
Authorized implementation + repeatable checks
             |
             v
EIEF Automation Engine: scheduling, monitoring, evidence and alerts
             |
             v
Independent review + exact-candidate validation
             |
             v
Authorized release decision and operational handover
```

At every stage, unresolved security findings or missing approvals remain visible. The framework aims to reduce repetitive coordination, improve consistency and make engineering decisions reviewable—not eliminate required human accountability.

## What EIEF does **not** claim to do

EIEF 1.0 is **not** an automatically running AI developer, autonomous production operator, penetration-testing platform, compliance certificate, hosted monitoring SaaS or disaster-recovery service. Specifically:

- Reading the skill does not grant access to repositories, databases, email, external AI services, servers or paid infrastructure.
- An AI assistant cannot claim code was changed, tests ran, notifications were delivered or deployments succeeded unless actual tools returned supporting evidence.
- The supplied security catalogue is an evidence-planning and review framework; a complete VAPT still requires authorized testing, appropriate specialist tools and independent assessment.
- The engine's local checks, backup adapters and dashboard are narrower than enterprise-wide security monitoring, production database recovery or centralized audit logging.
- External AI calls, vulnerability scans, application database backups and alert delivery require credentials, operator configuration, authorization and environment-specific validation.
- Passing a local test or automated gate does not substitute for independent review, product-owner acceptance or production release approval.

## Repository navigation

```text
eief/
├── README.md                          # This standalone introduction
├── .github/workflows/eief-engine.yml  # Manually triggered engine checks
└── skills/
    ├── eief-core/
    │   ├── SKILL.md                   # AI assistant skill entrypoint
    │   ├── agents/openai.yaml         # Skill display metadata
    │   ├── references/                # 18 modules, task routes and templates
    │   └── scripts/                   # Validation, packets, checkpoints, register and export
    ├── eief-automation-engine/
    │   ├── README.md                  # Technical operational reference
    │   ├── toolkit.py                 # Baseline, policy, gate, history, backup
    │   ├── automation.py              # Scheduler, approvals, jobs, dashboard server
    │   ├── integrations.py            # Scanners, providers, databases, notifications
    │   ├── ci.py                      # Test and evidence-check runner
    │   ├── test_*.py                  # Regression and synthetic adapter tests
    │   ├── live.html                  # Read-only local operations interface
    │   ├── docs/                      # Searchable HTML guide and config sample
    │   ├── deployment/                # Cross-platform deployment examples
    │   └── pipelines/                 # Scanner integration adapter
    └── portable/
        └── eief-core.md               # Portable standalone reference
```

## Version, responsibility and scope

**EIEF 1.0.0** is the initial product release of the Enterprise Intelligent Engineering Framework. Its scope is the software engineering method, security assurance catalogue and optional automation implementation contained in this repository.

Adopt only the controls relevant to the project, keep sensitive evidence and credentials out of Git, retain audit records in protected storage, and require explicit authorization for live testing, external communication, expenditure and release. Deployment and certification remain separate decisions supported by evidence—not automatic effects of adopting EIEF.

---

**EIEF — Engineering discipline, assisted by AI; execution supported by evidence; release governed by accountable people.**
