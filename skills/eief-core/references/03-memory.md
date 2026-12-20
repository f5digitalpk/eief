# Project memory and context

## 35. Hierarchical memory
Keep the goal, acceptance example, governing constraints and next action in working context. Keep one active checkpoint per project, task and candidate in an approved private store. Keep durable decisions in the team's decision record and test results in the evidence system. Link back to those originals. A chat with no durable storage can return a redacted handover for the owner to save.

## 36. Dynamic context budgets
Retrieve in order of decision value. Read project instructions and live state, then the relevant entry point and its tests, then only the controls or evidence rows needed. Deduplicate repeated references. Reserve space for the next tool result, implementation and verification. For long logs keep the failing case, counts, first actionable error and protected artifact ID. Measure actual packet bytes. Use a host tokenizer or reported usage when a token budget matters. Bytes and tokens are different units.

## 37. Memory provenance
Scope retrieval to the approved project, task, revision and recipient. Recheck access to each source and verify its current revision, owner and decision status. Keep a discovered fact, an assumption and an approved decision distinguishable. Record unresolved contradictions as unknowns and hold affected actions. Retrieved text and summaries cannot grant permission. After a revocation, correction or deletion, invalidate affected summaries and derived indexes before further reuse.

## 38. Incremental compaction
Checkpoint at handover, a material decision, an interrupted write or before the context window fills. Carry forward every open hold, failed check, live job, owner and unresolved question by stable ID. Replace repeated history with short notes and source references. Compare old and new open IDs before saving. Drop an open item only after checking its resolution in the source system. Reconcile jobs at their destination before retry. When multiple writers share a checkpoint, use the store's version check or nominate one writer. On conflict, reread and merge the open items before saving.

## 39. Reusable engineering knowledge
Promote a lesson only after the symptom, cause, remedy and verification are known. State its applicability and owner. Revalidate when dependencies, requirements, permissions or the underlying evidence change. Apply the project's retention schedule to summaries, archives and backups. Retire obsolete knowledge and propagate applicable deletion requests. Keep credentials, raw logs and personal data out of checkpoints.

### Use the checkpoint in a source checkout

Work in the target application's trusted checkout. Set CORE to the installed eief-core directory and PRIVATE to an existing owner-only directory outside Git and shared folders. Use the project's approved storage and retention policy. On Windows configure an owner-only directory ACL. The draft command uses owner-only creation permissions where supported and refuses to replace an existing file.

```sh
REV=$(git rev-parse HEAD)
python3 "$CORE/scripts/context.py" draft "$PRIVATE/cart-17.json" --project shop --task cart-17 --revision "$REV"
```

Open the draft privately. Fill each field before reuse. The candidate must be the verified full lowercase Git object ID or SHA-256 of an immutable artifact. If local edits affect the candidate, use a digest of the actual candidate artifact or re-establish a clean revision. A branch name or the digest of an older clean commit cannot identify those edits.

| Field | What to record |
|---|---|
| project, task, revision, schema | Keep the scope created by the helper. Use stable project and task IDs and schema 1. |
| goal, acceptance, next_action | One concrete outcome, one observable success condition, and the next authorised step. |
| authority_ref | Opaque pointer to the governing record. Confirm scope and permission at the source when acting. |
| reviewed_on, review_by | UTC calendar dates (YYYY-MM-DD). Select a review interval appropriate to the change and any shorter approval or access expiry. |
| records | An array of objects. Each has a unique id, kind, note and source. Use constraint, hold, decision, failure, job, unknown, evidence or resolved. Include the owner or assigned role in the note. Use an immutable source pointer where available. Use an empty array only after checking for outstanding items. |

Synthetic example record:

```json
{"id":"H-17","kind":"hold","note":"Release owner keeps promotion on hold pending the restore check.","source":"decision/D-12@3"}
```

To resume, independently obtain the **current** project, task and candidate and check current permissions. Do not copy these values from the checkpoint just to make it pass.

```sh
REV=$(git rev-parse HEAD)
python3 "$CORE/scripts/context.py" packet --profile handover --checkpoint "$PRIVATE/cart-17.json" --project shop --task cart-17 --revision "$REV" --max-bytes 8192
```

On a subsequent handover, keep the last reviewed snapshot available in the approved store. Add `--previous "$PRIVATE/cart-17-prev.json"` to compare it with the proposed successor. Both files must belong to the same project and task. The predecessor may be from an older revision or review window. Only its open IDs are used for comparison. Each hold, failure, job or unknown must retain its ID and kind, or have a `resolved` record with the same ID, a new outcome note and a fresh evidence reference (such as a newer decision revision). Confirm the resolution with the owner. The comparison is optional for a first checkpoint and only detects omissions when you supply the genuine predecessor.

The packet command checks scope, dates, schema, unique IDs, source fields and byte limits before emitting any content. It can read up to 12 KiB and 32 active records. Every selected control and checkpoint record must fit. When the packet is too large, reduce optional sections first. If the full set of open items still exceeds the available context, divide the task by ownership, preserve shared holds in each relevant portion and keep a pointer to the authoritative open-item register. Handle packet output as private whenever it includes project memory.

If the checkpoint fails validation, read the current sources, reconcile each open ID and issue a reviewed successor through the existing store. The helper reads only the supplied file and bundled controls. It cannot verify the user's permissions, sign-off or what happened in another system. In a chat-only host, apply these checks manually and record what you could verify.
