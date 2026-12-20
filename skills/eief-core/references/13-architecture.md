# Architecture

## 115. Architecture decisions
Record the problem, constraints, alternatives, evidence, tradeoffs, security, cost, reversibility, owner and reconsideration criteria. Link superseding decisions without erasing history.

## 116. Modular design
Separate presentation, domain rules and persistence. Define module boundaries, dependency direction and owners. Compare a modular monolith with distributed services using deployment, failure isolation and scaling needs. Test boundary contracts.

## 117. API governance
Publish versioned schemas, authentication, error semantics, limits and compatibility windows. Define webhook validation, duplicate handling and timeout behaviour. Test older supported consumers before rollout.

## 118. Maintainability
Use project conventions, focused modules, automated checks, meaningful errors and reviewable changes. Test critical rules and remove duplication where behaviour is established. Keep setup reproducible.

## 119. Technical debt
Record cause, user impact, recurring cost, affected components, owner and trigger for action. Separate material blockers from optional improvements. Revisit when maintenance or incident costs change.

## 120. Configuration
Version non-secret settings and validate schemas at startup. Keep secrets external, define flag owners and expiry, and compare environments before promotion. Test safe defaults and configuration rollback.

## 121. Technology lifecycle
Inventory versions, support periods, licences, upstream dependencies and replacement options. Schedule upgrades before end of support. Rehearse compatibility and migration with a recovery path.
