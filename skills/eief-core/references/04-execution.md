# Execution and providers

## 40. Deterministic orchestration
Track ready, leased, running, blocked, review, complete and failed states. Validate prerequisites before transitions. Persist job ID, owner, lease, input digest, timestamps, outputs and exit status. Require evidence for completion.

## 41. Idempotency and reconciliation
Assign each intended side effect a stable operation key. On timeout read the destination and reconcile before retry. If outcome is uncertain or duplicate protection absent, hold that operation. Test repeated delivery in isolation.

## 42. Bounded recovery
Set approved attempt, elapsed time and cost limits before work. Back off only for permitted transient infrastructure faults. Break the loop on no progress, unexpected failures, compromised evidence or budget breach. Preserve state and record the restart condition.

## 43. Dependency scheduling
Build a dependency graph with resource ownership and acceptance dependencies. Detect cycles. Prioritise work that shortens the critical path. Start independent eligible tasks when blocked and record why the blocked task cannot proceed.

## 44. Adaptive workloads
Use measured peaks and reservations to admit jobs. Reduce new concurrency under memory, storage or queue pressure. Respect leases and backup windows. Verify resource release and avoid preempting other projects.

## 45. Provider selection
Compare authorised models on representative tasks, review quality, latency, context capacity, data policy and measured cost. Use the least costly adequate option. Fall back to scripts or a prepared assignment when routing is unavailable.

## 46. Cross-platform continuity
Before transfer verify recipient, approved data scope and capability. Export a sanitised checkpoint with immutable references. Reconcile running jobs, permissions and latest revision at destination before claiming ownership. Prevent duplicate execution.

## 47. Capability checks
Record actual read, write, compute, review, notification and persistence capabilities. Use safe probes where allowed. Distinguish an available tool from successful execution. Supply a manual procedure for missing capabilities.
