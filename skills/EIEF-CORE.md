# EIEF Core 1.0 · Engineering with AI

[Start here](eief-core/SKILL.md) · [Task routes](eief-core/references/task-routing.md) · [Project memory](eief-core/references/03-memory.md) · [Preventive checks](eief-core/references/17-development.md) · [170-row map](eief-core/references/18-register.md) · [Portable edition](portable/eief-core.md)

Use the task routes to plan, build, debug, review or resume software work. The catalogue contains 153 controls across 18 modules. V001–V170 identify the supplied checklist lines in order. Ten repetitions point to earlier requests. These are normalised summaries. Preserve the original wording in your authorised audit system. Confirm truncated rows V065, V069, V071–073, V076, V080, V086 and merged V151 before closure. S and A labels retain their supplied meaning without an assumed mapping to a standard. Suggested role assignments require local confirmation.

## Start a change

> Apply EIEF Core to this change. Identify the affected checklist IDs and authority. Convert applicable risks into design requirements and synthetic regression tests. Separate CI evidence from operational and organisational evidence. Report open items, owners, deadlines and independent review status.

For example, a new customer export needs tenant isolation, minimum fields, authorisation, audit redaction and temporary-file cleanup. Review V031–043, V046, V070–073, V081, V098–100, V104 and V129 for scope. Have the privacy lead confirm purpose and transfer restrictions. Retain only protected evidence references.

## Local tools

Run inside skills/eief-core with Python 3.9+. Use a protected location outside version control for the register. Replace PRIVATE_PATH with an approved private path. No network or third-party packages are required.

```sh
python3 scripts/check.py
python3 scripts/context.py packet --profile feature --sections 143 --rows V100 --max-bytes 4096
python3 scripts/register.py init PRIVATE_PATH.json
python3 scripts/register.py check PRIVATE_PATH.json
python3 scripts/export.py --modules 7,11,17,18 > development.md
python3 scripts/export.py --folder distribution
python3 scripts/export.py > ../portable/eief-core.md
```

The register checks completeness of declarations. It cannot authenticate evidence or grant release approval. A verified row needs a separate reviewer. An exclusion needs rationale and approval. Keep unresolved requests pending and failed items linked to remediation. Do not treat every organisational record as a build dependency.

## Platform use

Use the full skill folder in compatible ChatGPT, Codex, Claude or Gemini environments. Where a Markdown-only skill is needed, import the exported distribution/eief-core folder using the host's supported format. For DeepSeek or another chat-only host, attach the portable document or paste a scoped packet after baseline review. Script execution, persistence and access depend on the host. Keep audit data private. This package adds no live workflow, scanner or deployment authority.
