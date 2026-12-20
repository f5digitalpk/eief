# EIEF Automation Engine · 2.0.0

EIEF Core remains the governing reference. V2.0 adds an opt-in orchestration layer while preserving the V1 CLI, database and tests.

**Start here: [How to Use EIEF Automation Engine](docs/How-to-Use-EIEF-Automation-Engine.html).** Download and open the HTML file locally for search and navigation.

From your trusted repository root (POSIX shell):

```sh
T=skills/eief-automation-engine
S="$HOME/.fast-track/alumverse"
python3 -m unittest discover -s "$T" -v
python3 "$T/toolkit.py" --state "$S" init alumverse  # new state only
python3 "$T/automation.py" --state "$S" init        # new V2 config only
python3 "$T/automation.py" --state "$S" daemon --interval 15
# In another terminal with the same variables:
python3 "$T/automation.py" --state "$S" serve
```

Open http://127.0.0.1:8765 locally. Stop with Ctrl+C. The default daemon runs only local baseline, monitoring, committed secret-indicator checks, documentation and toolkit database snapshots. No external operations, spending, deployment or AI API use are enabled by default. An interrupted running marker requires reconciliation.

- `automation.py`: recurring schedules, candidate-bound jobs, dependencies, capped local retries, external approval gates, live dashboard, status and reconciliation.
- `integrations.py`: provider APIs, approved local command/scanner adapters, HTTPS header checks, notifications, application backups and checksums.
- `deployment/database_adapter.py`: PostgreSQL/MySQL client wrappers and SQL Server reviewed-script adapter; requires distinct disposable restore infrastructure.
- `pipelines/trivy_adapter.py`: optional local filesystem scan, requires an installed Trivy and current offline vulnerability DB.
- `ci.py`: records toolkit regression tests and limited static scan, then evaluates release evidence. Use trusted separately supplied review JSON and actual application test/security integrations for release. `--checks-only` is deliberately a narrower CI smoke test.
- `.github/workflows/eief-engine.yml` at repository root: manual dispatch checks; no automatic hosted jobs or releases are enabled.
- `deployment/`: service, PowerShell and container examples; configure locally before use.
- `docs/configuration-example.json`: partial configuration to merge into your private configuration (replace all placeholders). The default `automation.json` is safe to commit.

The machine-readable approval is a restriction on an already authorized local operator, not an identity or signature system. Protect the state, policy, executable paths, provider keys, database client files, service account and CI configuration. Do not run privileged trusted tools against unreviewed code. Keep V4 register obligations and independent release acceptance separate. No production penetration test, live API call, external database restore or hosted workflow was run as part of development.

## Original V1 CLI reference

# V1 CLI · 1.0.0

A local companion to EIEF Core. It reads a Git revision, stores programme events in SQLite and exchanges review records through files. It uses Python 3.10+ and Git. No package installation, network service, cloud key or change to the V4 skill is needed.

## First run

Run from the root of a trusted checkout. Choose a new private state directory outside the checkout on a local disk. These examples use a POSIX shell. On Windows use the equivalent paths and restrict the directory with Windows access controls. One state directory belongs to one repository root and project.

```sh
T=skills/eief-automation-engine
S="$HOME/.fast-track/alumverse"
python3 "$T/test_toolkit.py" -v
python3 "$T/toolkit.py" --state "$S" init alumverse
python3 "$T/toolkit.py" --state "$S" baseline
python3 "$T/toolkit.py" --state "$S" monitor
python3 "$T/toolkit.py" --state "$S" dashboard
```

Open dashboard.html in the state directory. Regenerate it after changes. The snapshot covers the current commit, its jobs and 50 latest events. A new commit starts with an unknown gate. Previous history stays available. Run history to export the event list as JSON to a protected location.

## Ten capabilities and their limits

| Capability | Operation | Scope |
|---|---|---|
| Baseline and gaps | baseline | Checks tracked paths at HEAD against configurable indicators. Presence is a signal only. Reads optional register.json to summarise V4 declarations. |
| Policy | policy.json | Validates job and provider allowlists, mandatory checks, blocking severities and resource limits. Protect this file with OS controls. |
| CI/CD gates | gate | Evaluates trusted reports and returns a machine-readable result and exit code. Does not deploy. |
| Programme state | programme.db | Stores project identity, event history, jobs and handoffs. Use history to inspect records across revisions. |
| Scheduler | enqueue, tick, worker.py | Runs five built-in tasks with dependency, priority, delay and concurrency checks. No arbitrary commands. |
| Evidence | automatic event capture | Records time, revision, policy digest, job results and SHA-256 digests of submitted check artifacts. Retain original reports separately. |
| Resource monitoring | monitor | Samples free disk, CPU count, system load and available Linux host RAM where exposed. Thresholds govern new queued jobs. |
| AI coordination | handoff, receive | Transfers scoped review requests and reconciles replies. No automatic provider API calls or execution authority. |
| Recovery | backup, verify | Takes a consistent SQLite snapshot and tests a temporary restoration including integrity and project identity. |
| Dashboard | dashboard | Creates a standalone, read-only HTML snapshot of this project's queue, gaps, evidence and handoffs. |

## Connect evidence and CI

Review the private policy copied by init. The example thresholds and severities are configurable defaults. Use a trusted runner, protected policy and toolkit version, and clean checkout of the candidate. Never source an untrusted change's policy or execute its proposed scripts with privileged access. Use a separate state directory per concurrent CI run. The gate evaluates supplied declarations. It cannot authenticate the issuer or prove that tests were run. A trusted integration must collect actual results, verify reviewer identity and preserve original evidence.

Place report.json in the private state directory with a nonempty regular file beside it for each check. Use the project ID from init and full candidate commit from git rev-parse HEAD. Below is a deliberately blocked example. Replace all placeholders from the real run. Include all open findings. Accepted severities are critical, high, medium, low and info.

```json
{
  "project": "alumverse",
  "candidate": "REPLACE_WITH_FULL_COMMIT",
  "checks": {
    "tests": {"status": "pass", "artifact": "tests.log"},
    "security": {"status": "fail", "artifact": "security.json"},
    "independent-review": {"status": "skipped", "artifact": "review.txt"}
  },
  "findings": [{"id": "F-01", "severity": "high"}]
}
```

Use the following command as a required step after evidence collection. Propagate the exit status. Exit 0 indicates the configured checks passed, 1 indicates a hold and 2 indicates invalid inputs, denied operations or errors. Treat every nonzero exit as a stop. No exit code grants deployment approval. Direct jobs use the current HEAD and ignore uncommitted changes. An old report for another commit is rejected. Protect freshness within the same revision through run-specific state.

```sh
python3 "$T/toolkit.py" --state "$S" gate
```

For V4 register summaries, copy only an authorised private register to the state directory as register.json. Use V4's own register.py check separately for completeness. A summary never substitutes for independent review, an audit or proof of compliance.

## Run the queue

```sh
python3 "$T/toolkit.py" --state "$S" enqueue inventory baseline --priority 10
python3 "$T/toolkit.py" --state "$S" enqueue resources monitor --after inventory
python3 "$T/toolkit.py" --state "$S" enqueue snapshot dashboard --after resources --delay 5
python3 "$T/worker.py" --state "$S" --ticks 4 --interval 3
```

Each tick claims at most one eligible job at the current commit. IDs are unique across the state directory. Dependencies must already exist at the same revision and finish successfully. Failed jobs never auto-retry. A worker exits on error. Schedule tick with an approved host scheduler for ongoing operation. Direct commands are operator actions outside the queue and should be coordinated. A queued dashboard reflects its own running state at capture.

If a worker is interrupted, inspect history and actual outputs. After confirming the worker is stopped and reconciling side effects, run resolve JOB_ID EVIDENCE_ID to mark the running job failed and clear the hold. Use new IDs for authorised replacement jobs and dependants. No automatic lock stealing occurs.

## Exchange review packets

Use opaque non-sensitive project, job and evidence IDs. Only local is enabled initially. Approve the destination and data handling before adding a provider alias to the private policy. Confirm recipient and revision manually. The commands never transmit the files.

```sh
python3 "$T/toolkit.py" --state "$S" handoff inventory local > "$S/request.json"
python3 "$T/toolkit.py" --state "$S" receive "$S/reply.json"
```

Between these commands, have the reviewer return a JSON object with exactly id, candidate and provider copied from the request, evidence set to an opaque reference and recommendation set to review or hold. The toolkit rejects replay, revision mismatch, unapproved providers and changed job status. A received reply is advisory. Verify origin and record any required formal decision separately.

## Recovery and protection

Run backup and retain the returned digest independently. Run verify BACKUP_PATH EXPECTED_SHA256 against an authorised copy. Each check restores to a new temporary directory, verifies the digest, opens the copy read-only and checks SQLite integrity, project ID and table counts. It never overwrites working state. A snapshot taken during a job can contain a running marker. Reconcile before reuse.

The private database, snapshots, reports, policy and dashboard require controlled storage, retention and separate offsite protection. The database backup excludes policy, evidence files, application data and infrastructure. Store those separately. There is no built-in encryption, remote replication, retention purge or automated production failover. Monitor disk growth. SQLite history is writable by the local owner and does not provide independent tamper resistance.
