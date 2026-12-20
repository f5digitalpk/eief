# Choose a software delivery route

Use the repository's language, test runner, build system and supported platforms. Record the acceptance example in the user's terms. Expand the route when a design choice changes who can access data, what can break or how the change can be reversed. The packet profiles listed below are starting selections. Add individual controls and evidence rows for the actual change.

| Packet profile | First move | Evidence to finish |
|---|---|---|
| greenfield | Identify the primary user, critical journey, constraints and external systems. Choose the simplest viable deployment and persistence model. | Run one small journey from real entry point to observable output. Document how a new contributor can repeat it. |
| feature | Trace one supported caller through validation, storage and response. Write an acceptance example and a rejected example. | Show the behaviour through that caller, including permissions and compatibility for affected users. |
| fix | Reproduce the symptom with a synthetic case and identify the first incorrect state. | Show the regression case failing before the fix where feasible, then passing after it. Check neighbouring behaviour. |
| refactor | Identify public contracts and add a characterisation check for behaviour callers rely on. | Compare externally observable results before and after. Check the transition path for existing callers. |
| migration | Inventory old data and clients. Plan expansion, backfill, verification and cutover, with recovery criteria. | Test mixed versions, interrupted and repeated work, reconciliation, and a recovery rehearsal on isolated data. |
| performance | Establish a representative workload and a baseline for peak memory, latency and correctness. | Run comparable trials, include input sizes and variability, and confirm correctness and recovery after load. |
| review | Trace each proposed change to its caller and business invariant. Check the evidence against the exact candidate. | List reproducible findings and residual gaps. Identify separately which decisions require an independent owner. |
| recovery | Identify the last known good state, pending side effects and recovery objective. | Verify the restored user journey and data point in an isolated environment. Record elapsed time and any remaining gap. |
| handover | Reconcile scope, current candidate, decisions, failed checks and live jobs. | Have the successor locate the original evidence and identify the next authorised action from the checkpoint. |

## Adapt the checks to the product

- **Library or CLI** — exercise its documented public entry point from a clean consumer, check exit codes or error contracts, and test an older supported input.
- **Web, mobile or desktop UI** — exercise the primary journey with the supported input methods, loading, empty and error states. Verify keyboard and assistive access. Test reconnect or offline behaviour when promised.
- **Service or event worker** — test contracts, cancellation, duplicate delivery, timeouts and idempotency at the boundary where side effects occur.
- **Data or ML pipeline** — pin the input and model or transformation version. Verify schema, leakage boundaries, representative quality metrics and replay with synthetic or approved data.
- **Embedded or real-time software** — identify timing, memory and hardware constraints. Distinguish simulator evidence from checks that require the target device.
- **Infrastructure or regulated systems** — review the plan and recovery path in an isolated environment. Name the accountable specialist and required evidence for reserved decisions.

If several surfaces change, test the boundary between them. When tool access, specialist review or hardware is missing, report the specific acceptance test that remains open.
