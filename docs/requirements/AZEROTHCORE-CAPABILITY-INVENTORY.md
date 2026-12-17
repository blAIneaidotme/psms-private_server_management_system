# AzerothCore capability discovery — proposed requirements inventory

**Date:** 2026-12-16  
**Status:** Discovery draft — not approved architecture, implementation, deployment, or cross-platform contract.  
**Scope:** PSMS, the game-independent private server management hub, using AzerothCore as the first requirements-discovery domain.  
**Authority:** Owner direction, 2026-12-16: collect desired capabilities for AzerothCore, then compare with ARK, Killing Floor 2 and future games. Recover existing Realm Control artifacts as historical engineering evidence; do not accept their architecture or behavior merely because they exist.

## 1. Purpose and method

Describe what an operator needs to know, decide, and accomplish before deciding how the platform will do it. This inventory separates reusable management needs from optional cross-game capabilities and AzerothCore-specific semantics. A capability is a desired outcome, not a claim that a corresponding API, UI, game command, implementation, or validation exists.

This is a first discovery pass, not a final product specification. The classifications and acceptance signals below are proposed analytical work, subject to owner review and comparative discovery for other game families. The historical requirements, operational evidence, and rejected or superseded approaches remain unchanged.

**Classification:**

- **C — common candidate:** likely reusable management capability; do not require a particular backend, storage engine, network topology, process manager, or game technology.
- **O — optional reusable candidate:** applicable only to titles or deployments that declare and validate support. An unsupported capability must not be presented as an executable operation.
- **A — AzerothCore-specific candidate:** semantics, dependency constraints, or compatibility evidence particular to the AzerothCore integration. May reveal broader concepts later, but is not presumed part of the common core.

**Basis:** H = historically documented requirement or owner direction; D = derived requirement proposed from documented incidents or constraints; P = additional proposal to evaluate with the owner. A basis of H does not independently constitute approval of new PSMS architecture. Evidence labels refer to the source index in section 7.

## 2. Shared management capability candidates (18)

| ID | Desired capability | Observable outcome / acceptance signal | Basis |
|---|---|---|---|
| C01 | Host and environment inventory | Identify the host, OS, architecture, available runtime and storage; show identity and freshness; distinguish local, unavailable, and unknown state without guessing. | H: R1, R2, R6, E1 |
| C02 | Server registration and discovery | Register distinct installed and planned instances with stable identity, display name, purpose, installation/runtime references and expected configuration; distinguish defined, installed and observed instances. | H: R1, R2 |
| C03 | Component and dependency visibility | Show which services or components belong to an instance and which are shared; show required dependencies and affected dependents before operations. A stopped game server is still observable. | H: R2, R3, E5 |
| C04 | Lifecycle control | Start, gracefully stop and restart one eligible server or supported component independently; report progress, outcome and actual resulting state rather than merely request acceptance. | H: R1, R3, E2, E5 |
| C05 | Deliberate batch and selective operation | Operate explicitly selected targets; preview affected targets and dependencies; individually report partial success/failure. An inventory of six configured servers does not imply they must all run. Never activate unrelated instances implicitly. | H: E2, E4, E5 |
| C06 | Health and readiness | Distinguish not installed, intentionally stopped, starting, running/ready, degraded, stopping, failed, and unknown/unreachable observations; do not confuse a process or open port with proven service readiness. States are examples, not a selected enum. | H/D: R1, R5, E3, E6 |
| C07 | Capacity and resource awareness | Display host and instance CPU, memory, storage, load and available signals; warn or reject operations when required storage/resources are absent or insufficient. Distinguish observation from admission decisions. | H: R1, R2, R6, E4 |
| C08 | Configuration inventory and safe changes | Compare expected versus observed settings, inspect editable settings under appropriate permissions, validate and preview changes, preserve previous versions, and identify required restart or rollback; never disclose secrets in ordinary views. | H/D: R1, R2, E6 |
| C09 | Endpoints and connection readiness | Inventory service addresses, ports, conflicts and approved exposure purpose; validate intended connection independently of internal process health. A public gameplay endpoint does not convey administration access. | H: R2, R3, R5 |
| C10 | Logs and diagnostics | Select an instance or component; view current/historical logs and relevant diagnostic evidence, searchable where supported; preserve native detail, bound output, redact secrets and avoid unrelated private data. | H: R1, E2, E6 |
| C11 | Version, compatibility and deployment drift | Display expected and observed version/artifact/config identities separately, detect mismatches, record compatibility and validation evidence, and avoid inferring deployment equality from Git equality alone. | H/D: R2, R4, E5, E6 |
| C12 | Install, provision and release deployment | Inspect prerequisites, target, placement and artifacts; explicitly stage, validate and deploy approved releases without modifying development sources or unrelated instances. Track install versus configured versus operational status. | H: R1, R4, R5, R6 |
| C13 | Governed update and rollback | Preview changes and support an approved plan including maintenance impact, appropriate backup, apply, readiness checks and rollback conditions; do not claim success on download/build alone. | H: R1, R2, R4, R5 |
| C14 | Backup inventory and verification | Show what persistent state belongs to each instance/component, dependency scope, retention, backup age, checksum/integrity and consistency evidence; clearly distinguish a file that exists from a verified backup and a proven recoverable backup. | H: R1, R2, E6 |
| C15 | Restore and recovery validation | Restore only to approved targets using server-aware procedures, preserve pre-restore state where feasible, demonstrate readiness and data integrity, and distinguish tested restores from backups never restored. | H/D: R1, R5, E6 |
| C16 | Safe duplication, migration and decommissioning | Show exact source/destination, affected data, conflicts, compatibility and recovery plan; copy-only by default for migration with original evidence retained. Removal or destructive state changes require separate explicit authorization. | H: R1, R6, E3, E4 |
| C17 | Operation planning, progress and audit | Show target, requested intent, prerequisites, risk, confirmation/authorization as appropriate, in-flight state, final result and validation/rollback evidence; prevent accidental duplicate requests and refuse ambiguous/unavailable targets. Capture failures as evidence. | H: R3, R7, E2, E5 |
| C18 | Authorization, isolation and protected credentials | Separate observation from control, privileged and destructive actions; scope access to targets and capabilities, keep credentials and unrestricted privileged interfaces out of the ordinary user-facing surface, log actions without disclosing secrets, and keep gameplay access distinct from management access. | H: R3, R7, R8 |

Common does not mean mandatory for all integrations. An integration may support observation but not provisioning, backups, or controlled changes. Requirements discovery should determine the minimum common vocabulary and any optional capabilities; technology selection follows later.

## 3. Optional, potentially reusable capabilities (7)

| ID | Desired capability | Observable outcome / acceptance signal | Basis |
|---|---|---|---|
| O01 | Player visibility and administration | Where supported, expose aggregate player count, session or connection state, bounded administrative actions, and relevant permissions. Minimize personal data; no assumptions about how accounts or sanctions are implemented. | H/P: R1, E2 |
| O02 | Player-facing operational communications | Where supported, send an authorized maintenance announcement or restart warning to the intended instance; show delivery outcome and retain an appropriate audit record. Distinguish messaging from gameplay automation. | H/P: R1 |
| O03 | Scheduled maintenance and automation | Define visible, reviewable schedules for backups, restart, maintenance or health checks; apply explicit target and authorization policy, resource constraints and safe handling of missed/failed executions. No automatic all-instance startup by default. | H: R1, E4 |
| O04 | Server-specific command catalog and bounded console | Offer supported diagnostic and administration operations with declared inputs, scope, permission, compatibility, risk and validation. Unsupported or unresolved commands are unavailable. Unrestricted raw host/database command execution is not a default feature. | H: R3, R7, E2 |
| O05 | Mod, addon, plugin or package deployment inventory | Track exact package/version identity, dependencies, licensing/provenance, required client assets and compatibility; apply only approved releases; identify installation, upgrade, removal and rollback impact. Management tracks artifacts, not gameplay implementations. | H: R2, R8, R9 |
| O06 | Client discovery, profiles and launch orchestration | Where appropriate, select a compatible client profile and explicitly request local launch or connection; distinguish client launch from server health and do not distribute proprietary client assets or expose private shortcut IDs. | H: R2, R8, E2, E5 |
| O07 | Experimental/staging environments and promotion | Classify clean controls, research, development, integrated and disposable environments; keep exploratory state isolated, preserve an approved baseline, compare evidence and require an explicit release/promotion decision. Do not automatically promote a successful build. | H: R2, R4, R5, R6 |

Open optional candidates, requiring owner discovery beyond the historical records: map rotation policies, session/event scheduling, game-specific whitelist and moderation features, alert notifications, unattended recovery policies, and multi-host coordination. These are not assertions about any game or commitments to implement them.

## 4. AzerothCore-specific capability candidates (9)

| ID | Desired capability | Observable outcome / acceptance signal | Basis |
|---|---|---|---|
| A01 | Realm identity and registration | Observe and manage intended realm ID, name, endpoint, visibility and configuration together; detect duplicate identities/ports and divergence between configured and registered realms. Existing historical IDs are fixtures, not defaults. | H: R2, E3 |
| A02 | Shared authentication visibility and independent control | Show shared login service and backing authentication database separately from worlds. Support individually bounded start/stop/restart if appropriate; preview dependent impact before disruptive actions. Start of shared infrastructure must not silently start every realm. | H: R2, E4, E5 |
| A03 | Dependency-safe realm lifecycle | Coordinate world, realm persistence and shared login dependencies with observable readiness and ordering, honoring explicit per-realm intent. Shared-service shutdown must not leave dependent worlds running against unavailable required services. | H: R2, E2, E5 |
| A04 | Realm-local persistent data | Keep character and world state, configuration, logs, manifests and backup ownership scoped per realm; sharing authentication does not imply shared character/world state. Inspect and label any approved exception. | H: R2, E3 |
| A05 | Realm provisioning and clean ancestry | Provision from a deliberately chosen, verified source/template; retain baseline without repurposing; prevent derived features or data from leaking into another research realm, detect target collisions, and validate registration/readiness before claiming success. Historical owner rule: use the approved Vanilla-derived parent for the discussed deployment; later baseline selection must be explicit. | H: R2, R4, E3 |
| A06 | Core/module/data/client compatibility evidence | Record exact core and module revisions, derived build/artifact identity, dependency/toolchain, database revision, required client-data/profile and compatibility. Distinguish a successfully started world from verified client authentication, realm visibility and functional gameplay. | H: R2, R4, R5, R9, E6 |
| A07 | Realm-aware backup, restore and migration coordination | Account for auth/character/world dependencies, logical versus coherent physical backups, runtime configuration and artifact pins. Validate targeted restore and compatibility without implicitly replacing another realm or shared auth. No ordinary file-copy assumption for live databases. | H: R2, R5, R6, E4, E6 |
| A08 | Explicit account or character portability boundary | Common login may be shared; cross-realm character copying/transfer is an optional, separately approved and compatibility-governed operation, never automatic duplication. PSMS may coordinate a supported operation but gameplay eligibility and semantics remain ExosWoW/server-authoritative. | H: E2, E3, R8 |
| A09 | AzerothCore release and gameplay boundary | Register and apply compatible, approved ExosWoW releases and consumption evidence. Track installed modules, configuration, database migration compatibility and client requirements without implementing gameplay mechanics, module source, addon behavior, or arbitrary protected gameplay state writes. | H: R8, R9 |

The six historical realm names (Vanilla WotLK, Faction Free, Worgoblin, ARAC, Ultimate and CompAInion) are valuable discovery scenarios. The clean baseline and the derived playable Vanilla environment are distinct. Neither a six-realm topology, a particular auth arrangement, Docker Compose, MySQL, the legacy controller/dashboard, or a client-launch mechanism is accepted as a PSMS-wide architectural constraint.

## 5. Requirement-driving historical failures and owner corrections

| Evidence | Preserved lesson for requirements discovery |
|---|---|
| Stopped/missing state confusion | Inventory, observed state, readiness, failure and deliberately stopped status are different. A management view must remain available when the target fails. |
| Derived realm contaminated by an incorrect clone parent | Provisioning must validate explicit ancestry and isolation; source selection is an operator decision, not an inferred convenience. |
| Request appeared stuck although servers were starting | In-flight requests need progress, duplicate-request prevention, final result and actual-state validation. |
| Internal stable deployment differed from development workspace | Source, intended release and observed runtime are separate objects of evidence; a repository change is not a deployment. |
| Simultaneous startup caused severe slowdown | Resource awareness and explicit selected targets matter. Defined instances do not all need to run. |
| Shared auth service displayed but could not be controlled individually | Component visibility should be paired with supported individual controls, dependency-aware impact and honest results. |
| Healthy services coexisted with gameplay defects | Infrastructure readiness, client connectivity and gameplay validation must remain separate checks and authorities. |
| Backup file/format/checksum tests did not include restore testing | Backup existence and integrity evidence must never be represented as demonstrated recovery. |
| USB/mount/path instability previously interrupted operation | Required storage identity and availability must be checked before any affected read/write or runtime operation; never write to a stale mountpoint instead of the expected volume. |

## 6. Review questions and cross-game comparison boundary

The next requirements-discovery domain should be independently investigated before these classifications become a common PSMS contract. ARK and KF2 are target games, not validated implementations in this draft. Compare the actual operational tasks, installed-server variants, supported administration interfaces, persistence, update and compatibility constraints without importing AzerothCore assumptions.

Open owner decisions for the requirements phase:

- Which operator functions must be available in the everyday hub, and which should be intentionally hidden or excluded?
- Should remote management, moderation, scheduling, client launch and multi-host control be in the initial scope or optional later scope?
- What granularity of health, player visibility, resource measurements and retention is desired?
- What types of privileged, destructive, cross-instance, or cross-game automation remain forbidden or approval-gated?
- Which capabilities are genuinely common after evidence-based comparison of the other server families?

**Explicit non-decisions:** no technology stack, service or process topology, database schema, host agent, transport, adapter API, operation schema, UI framework, legacy migration strategy, access implementation, deployment workflow or release milestone selected. No legacy code or service has been promoted. The historical artifact recovery stream can continue independently of capability discovery. The future design may reuse, replace or reject implementation ideas only after comparative requirements and owner decisions.

## 7. Evidence index

The following sources are already tracked and pinned in the recovered repository or its historical source ledger. Existing source labels and maturity claims remain intact. This pass read the historical requirements, project documentation, recovery evidence, and relevant reconciled conversation findings; it did not re-certify every raw conversation, recreate proprietary content, test current servers, or recover the not-yet-uploaded local dashboard archive.

- R1 — [PSMS README and historical capability proposal](../../README.md).
- R2 — [Original multi-realm and module integration requirements](../../adapters/azerothcore/realm-control/history/original/main/docs/requirements/multi-realm-and-module-integration-requirements.md); [multi-realm architecture](../../adapters/azerothcore/realm-control/history/original/main/docs/architecture/multi-realm-architecture.md).
- R3 — [Original Realm Control requirements](../../adapters/azerothcore/realm-control/history/original/main/docs/requirements/realm-control-requirements.md); [historical operation broker proposal](../../adapters/azerothcore/realm-control/history/original/main/docs/architecture/command-broker-and-execution-model.md).
- R4 — [Original server progression and promotion architecture](../../adapters/azerothcore/realm-control/history/original/main/docs/architecture/server-progression-and-promotion-architecture.md); [build sequence requirements](../../adapters/azerothcore/realm-control/history/original/main/docs/requirements/server-build-sequence-requirements.md).
- R5 — [Original lifecycle acceptance criteria](../../adapters/azerothcore/realm-control/history/original/main/docs/requirements/acceptance-criteria.md).
- R6 — [Original temporary staging requirements](../../adapters/azerothcore/realm-control/history/original/main/docs/requirements/temporary-staging-workspace-requirements.md).
- R7 — [Original command definition requirements](../../adapters/azerothcore/realm-control/history/original/main/docs/requirements/command-definition-requirements.md).
- R8 — [PSMS–ExosWoW integration boundary](../integrations/PSMS-EXOSWOW-BOUNDARY.md).
- R9 — [Original feature package requirements](../../adapters/azerothcore/realm-control/history/original/main/docs/requirements/feature-package-requirements.md) and [project service boundary](../../adapters/azerothcore/realm-control/history/original/main/docs/requirements/azerothcore-project-service-boundary.md).
- E1 — [Recovery report](../../adapters/azerothcore/realm-control/recovery/RECOVERY-REPORT.md), [deployment evidence](../../adapters/azerothcore/realm-control/recovery/DEPLOYMENT-EVIDENCE.md), and [conversation coverage ledger](../../adapters/azerothcore/realm-control/recovery/CONVERSATION-COVERAGE.md).
- E2 — [Steam Deck Server Restart](https://github.com/blAIneaidotme/exoswow-azerothcore/blob/393ddf64967f3c80ba40a6932fa2ea41678b7041/reconciliation/operational/05-steam-deck-server-restart.md) and [Web Interface for Server Control](https://github.com/blAIneaidotme/exoswow-azerothcore/blob/393ddf64967f3c80ba40a6932fa2ea41678b7041/reconciliation/operational/11-web-interface.md).
- E3 — [Assistance in Troubleshooting](https://github.com/blAIneaidotme/exoswow-azerothcore/blob/393ddf64967f3c80ba40a6932fa2ea41678b7041/reconciliation/operational/06-assistance-troubleshooting.md) and [System Handoff and Operations](https://github.com/blAIneaidotme/exoswow-azerothcore/blob/393ddf64967f3c80ba40a6932fa2ea41678b7041/reconciliation/operational/08-system-handoff-operations.md).
- E4 — [Move Data to Local](https://github.com/blAIneaidotme/exoswow-azerothcore/blob/393ddf64967f3c80ba40a6932fa2ea41678b7041/reconciliation/operational/14-move-data-to-local.md).
- E5 — [Diagnose WoW Launch](https://github.com/blAIneaidotme/exoswow-azerothcore/blob/393ddf64967f3c80ba40a6932fa2ea41678b7041/reconciliation/operational/21-diagnose-wow-launch.md).
- E6 — [Diagnose AzerothCore Setup](https://github.com/blAIneaidotme/exoswow-azerothcore/blob/393ddf64967f3c80ba40a6932fa2ea41678b7041/reconciliation/operational/23-diagnose-azerothcore-setup.md).

**Result:** 34 grouped capability candidates (18 common, 7 optional reusable, 9 AzerothCore-specific); all are discovery outputs pending owner review and cross-game comparison. No implementation or architecture approval.
