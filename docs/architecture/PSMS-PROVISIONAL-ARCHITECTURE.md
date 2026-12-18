# PSMS — provisional architecture for owner review

**Date:** 2026-12-18  
**Status:** Proposed; not selected, implemented, deployed, or experimentally validated.  
**Evidence baseline:** [comparison checkpoint c465587](https://github.com/blAIneaidotme/psms-private_server_management_system/commit/c46558791f2691d380770bca84e0d70af5af5672); [21-family comparison](../requirements/CROSS-GAME-REQUIREMENTS-COMPARISON.md), [23 edition profiles and 26 conflicts](../requirements/CROSS-GAME-PROFILE-AND-CONFLICT-REVIEW.md). See [responsibility routing and coverage ledger](PSMS-DESIGN-TRACE.md) and [boundary acceptance review](PSMS-DESIGN-BOUNDARY-REVIEW.md).

## 1. Product boundary

PSMS is an independently usable, self-hostable private server management system. An operator should be able to discover, provision or register, configure, operate, observe, maintain, and protect their servers through a unified management experience. It is not a game launcher distribution, an emulator, a game content development framework, or a guarantee that every game or build is supported. Game-specific gameplay development remains outside PSMS (including the [ExosWoW boundary](../integrations/PSMS-EXOSWOW-BOUNDARY.md)). PSMS can manage a game-supported configuration, release or extension without owning the implementation of its gameplay.

Requirements are the union of the independently studied games, not a lowest-common-denominator list or the architecture of the first two games. A user may run one active logical deployment with cooperating services (the owner's intended usage) or several unrelated or related deployments (other operators). Neither mode dictates the global topology. Linux and Windows management are target requirements; the actual server host, runtime, architecture and game/client compatibility are separate profile decisions. Future PS3 multiplayer considerations remain in discovery; no protocol support, title, client modification, or console integration is implied.

PSMS must not require the author's Steam Deck, disk paths, accounts, network, paid service, or an external hosted control plane. It must not distribute proprietary game clients, assets, unauthorized server materials or private state. Each operator supplies authorized artifacts and entitlements. License and dependency review precedes public packaging.

## 2. Proposed organizing principle

**A capability-aware, resource-oriented management control plane with a local or remote execution boundary.**

* A deployment is the operator's logical management unit, not a process, realm faction, map file, host, match or network port.
* A deployment references resources and their relationships: services, process roles, datasets, endpoints, config, extension and release artifacts. Each resource has an independently recorded owner, scope and lifecycle. Roles may coexist in one process; a resource may be shared by explicitly linked deployments. The topology model supports both a simple one-process server and distributed dependencies.
* A versioned native profile describes supported artifact/build/client combinations, configuration authorities, operations, probes, persistence contracts and dependencies. Native providers contribute bounded ways to carry out these operations. A profile is not a guarantee that it works on any host. Preserve exact native distinctions and explicit unknowns.
* One common operator intent can have different native mechanisms, different required inputs and different acceptance criteria. No capability provider may silently replace a missing operation with arbitrary console, shell, DB edits, an unrelated native command or a guessed setting.
* A management operation plans and authorizes effects against concrete targets; observations reconcile expected and actual outcome. Control-plane data and authoritative game state remain different stores.
* A modest deployment may combine the logical modules in one local application. The design does not require separately deployed microservices, containers or any particular framework. Remote execution is an optional placement mode; no requirement for a permanent internet connection to a central PSMS server.

```mermaid
flowchart TD
    O[Operator] --> M[R01 Management and authority]
    M --> P[R07 Operation orchestration]
    M --> V[R09 Observation and diagnostics]
    P --> C[R02 Profile and evidence registry]
    P --> T[R04 Deployment and resource registry]
    P --> A[R05 Artifact lifecycle]
    P --> F[R06 Configuration and extensions]
    P --> D[R08 Persistence and recovery]
    P --> N[R10 Native gameplay administration]
    P --> E[R11 External connectivity and integrations]
    A --> H[R03 Host execution and placement]
    F --> H
    D --> H
    N --> H
    E --> H
    H --> G[Actual host and authorized native resources]
    V --> H
    V --> T
    V --> C
    V -. outcome evidence .-> P
```

Arrows denote logical calls/dependencies, not APIs or compulsory process boundaries. R01/R07 also evaluate authorization and policy together; R03 rechecks action scope at the execution boundary. Every effect-producing domain contributes plans to R07 rather than bypassing it. R09 uses scoped observation/probe contracts; observations never directly trigger an effect outside an authorized policy and operation. R11 may also supply authorized external observations; R03 is the execution/transport boundary, not a claim that remote services run on the game host.

## 3. Logical responsibilities and ownership

| ID | Responsibility | Owns / supplies | Must not own or assume |
|---|---|---|---|
| R01 | Management and authority | User-facing management surface; local/remote operator identities, authorization, impact review, consent, secret references, audit policy, redacted evidence access, safe action availability. | No gameplay identity equivalence; no UI path bypasses operation/host restrictions. |
| R02 | Profile and evidence registry | Versioned product-independent profile IDs; native/server/client/runtime facts, provenance, licensing/acquisition constraints, feature predicates, acceptance evidence, unresolved contradictions, support state, provider and schema revision. | No support claims from package names, source enums or absence in docs; does not run servers or redistribute rights-restricted files. |
| R03 | Host execution and placement | Registered host identities and execution trust, OS/architecture/runtime discovery, local/remote process and service handles, endpoint binding and storage/capacity fit, bounded transport, process supervisor integration, scoped native execution. | No hard-coded author paths; no global shell by default; no process-liveness equals game-readiness claim; not a gameplay identity store. |
| R04 | Deployment and resource registry | Logical deployment IDs, topology, native IDs, resource kinds, roles, placement, ownership, dependency/share/route/consistency links, isolation and impact analysis, desired registration vs discovered inventory. | No forced one-process-per-role, one-world-per-server, or universal fixed port list. Never invent a dependency based on the name alone. |
| R05 | Artifact lifecycle | Authorized sources, versioned manifests/digests, acquisition, resume/cache/verification, staging/build/install/repair, release change planning, artifact retention, package provenance and matching rollback prerequisites. | No implicit auto-download/start/update, silent entitlement acceptance, or authoritative-world overwrite. |
| R06 | Configuration and extensions | Exact profile schemas/precedence, typed optional intents, original native configuration and unknown preservation, desired/pending/effective revisions, map/content selection, native rule choices, mod/patch/dependency/order/ABI manifest and validation. | No uniform difficulty schema or heuristic translation; no gameplay code authorship; never auto-execute untrusted extensions. |
| R07 | Operation orchestration | Target-scoped operation plans, dependency order, prerequisites, policy/approval check, locking/leases, schedules, maintenance, graceful stop/drain/start/restart, time-bounded execution, cancellation and partial/unknown outcomes; durable operation checkpoints. | No assumed idempotency or universal force timeout. Does not bypass native capability or claim compensation always exists. |
| R08 | Persistence and recovery | Data ownership/classification, protected vs replaceable, consistency sets, save/flush protocols, backup manifests, retention, restore/verify, DB bootstrap and migration, copy/reset/transfer data impact, recovery tests; recordings as distinct historical artifacts. | No assumption one folder or DB is sufficient; no promise server controls client-owned or transient data; no implicit destructive action. |
| R09 | Observation and diagnostics | Freshness and provenance of process, endpoint, dependency, game/session readiness, logs/metrics and diagnostic observations; expected transitional states, normalized result plus native evidence/redaction; recovery evidence. | No unknown=zero, port=open=playable, API absent=crash, or indiscriminate private data export. |
| R10 | Native gameplay administration | Profile-specific operation catalog and authorization context for account, admission, player, moderation, session/match/world operations, native protocol and command providers; bounded request/response semantics. | No universal RCON, account/GM/DM model, or arbitrary SQL/console fallback. Does not write gameplay mods. |
| R11 | External connectivity and integrations | Optional directory/listing, relay, matchmaking, external auth, companion/wrapper/notifications and integration state, explicit egress and degradation/fallback; endpoint advertising separate from local binds. | No mandatory third-party registration, credential leakage, universal offline fallback, or assumed crossplay. |

These are eleven logical boundaries, not eleven installable programs. R01 owns the policy and human-facing decision; R07 owns sequencing and durable execution state; R03 owns enforceable host-scoped effects. R04 owns references and relations; R08 owns the consistency/recovery contract for data; R05 owns immutable release artifacts; R06 owns config/extension intent and effective revision; R02 owns profile knowledge and R09 owns observations. R10 and R11 supply native and external bounded operations, not independent bypasses. This division is a proposal, chosen to accommodate the comparison's union with fewer components than comparison topics.

## 4. Logical records and relations (not a database schema)

| Record | Important distinct fields/relationships |
|---|---|
| Operator / grant / secret reference | Actor, target scope, action, conditions, approval/expiry, secret provider reference. Player identity is a separate native identity, possibly scoped to backend/world and version. No raw secret in repository, plan, telemetry, audit or preview. |
| Profile / capability / evidence | Game family, edition, implementation/build, profile revision, host/client compatible combinations, native mechanism, input schema, enablement/permissions, read/write classification, pre/postconditions, possible side effects, source/evidence and validation scope. |
| Host / execution binding | Stable host ID, runner/trust identity, native vs compatibility runtime, observed capabilities, privilege scope and reachability; measured capacity and reservation/placement. |
| Deployment | Stable PSMS ID, profile/revision, operator-defined name, placement constraints, allowed operating policy, references to native resource identities. One deployment may use several hosts/components and endpoints. |
| Resource / relationship | ID, type, native identity, owning deployment or explicit shared owner, placement, desired association, observed association. Edges for requires-before/readiness, shares, routes-to, owns, uses, consistency-with. Distinguish ownership and a reference to a dependency; only lifecycle-owning edges authorize teardown. Disallow unsafe dependency cycles; explicitly model native coordination cycles before permitting actions. |
| Artifact / installation / configuration revision | Authorized source, version/hash/channel/ABI, dependency and compatibility evidence; staged vs installed artifact; original format and native precedence, pending/effective revision and change impact. Unknown settings remain unchanged unless explicitly replaced. |
| Dataset / consistency set / recovery point | Data location reference, kind (authoritative/derived/importable/transient/client/external), owner, sensitivity, exact generation, dependencies, matching artifact/profile/config and recorded consistency method; complete result and independent restore verification. |
| Operation / plan / step / event | Request and target IDs, profile/effect revision, validated input, impact set and expected outcome, approvals and expiry, lock/lease, native invocation reference, attempts and outcome/evidence. Plan fingerprint binds review to target, version and inputs; changed impact invalidates approval. |
| Observation | Target, source/mechanism, native/normalized result, collection time, TTL, confidence, privacy class, reason for unknown; correlated against expected outcome without overwriting intent. |
| Optional native session/recording | Native world/match/session/character identity and scope, capacity and state definition; recording object/format/privacy/retention, never assumed to be restorable world state. |

Relations are proposed logical contracts, without choosing storage format or implementation interfaces. Native state remains native; PSMS stays authoritative only for its management metadata. Profiles and provider versions must be pinned to operations and accepted evidence; migrating profile metadata does not itself migrate game data.

## 5. State and capability semantics

Do not collapse the following dimensions to a single "online" boolean:

| Dimension | Examples / meaning |
|---|---|
| Registration and intent | discovered, registered, desired running/stopped, pending config/release, retired |
| Host/process | reachable/unreachable/unknown; starting/running/exited; actual process identity, stale observation |
| Dependency readiness | ready, loading, degraded, unavailable, unknown, relationship-specific |
| Game availability | starting, loading, idle/hibernating/paused, joinable, active, draining, unknown, down; profile defines meaningful values |
| Native session | persistent live world, named saved session, episodic match, lobby, active wave; absent or unobserved if not relevant |
| Connectivity | bound/listening, query responds, advertised/listed, relay/backend condition, actual authorized join; each different |
| Persistence | saving, quiesced, durable completed generation, dirty/unknown; known valid recovery point vs untested backup |
| Operation | proposed, blocked, awaiting review, authorized, executing, reconciling, succeeded, failed, partial, unknown, cancelled (cancellation is not undo) |

For every capability, retain separate **applicability** (applicable, not applicable, unknown), **implementation/availability** (native, supported wrapper, external-only, disabled/missing dependency, unsupported, unknown), **authority** (granted, denied, unknown), and **evidence** (documented, contradictory, unverified on installation, validated for exact profile/host). Readiness and compatibility evidence is scoped and expires when relevant versions or conditions change. If native validation is absent or execution is unsafe do not advertise it as ready to execute. Represent why, not fake success. The common UI may show an action's absence, dependency, evidence and instructions; it need not render unusable controls.

Example: save-and-stop intent for a persistent file world uses that profile's validated save-generation/stop mechanism; for a match-only server the appropriate profile may offer wait-for-round-end then stop with explicit match-loss warning, with no save claim. The generic intent is not a claim of an interchangeable native command.

## 6. Effect lifecycle and failure handling

1. Accept explicit intent, actor, target and selected profile revision; read actual discovered state and dependencies. Produce scoped plan, with expected pre/postconditions and effects on other deployments, datasets, endpoints, active sessions, licensing and external services. Refuse unresolved target identity.
2. Preview effect, reversibility, risk and evidence; require action-specific approval when policy requires it. For launch, inspect implicit effects (version conversion, wipe timer, new world/GUID, automatic mod updates, DB import). Approval of start is not approval of these extra changes. Missing protection/permission, unresolved profile, or ambiguous dependency blocks mutation.
3. Reserve necessary resource/consistency locks across the shared impact set; use fencing/concurrency controls to prevent stale executors acting on renewed operations. R03 verifies scoped host identity, operation authorization, profile/target binding, and least privilege. Execute bounded native actions, with explicit deadlines. Respect native save/drain ordering; destructive force stop is separate.
4. Observe actual native outcomes and correlate to durable operation records. Use specific postconditions (observed process AND dependency/game readiness or explicitly partial outcome, confirmed save generation, restored world and authorized join). Never declare success solely from a command acknowledgement.
5. Record outcome, evidence, warnings and redacted audit. Mark partial/unknown if connection is lost or native results are ambiguous; reconcile before retries. Retry only where safely idempotent or after verification; compensation needs its own validated prerequisites. Cancel prevents unsent effects; does not reverse completed changes. Preserve originals on uncertain migration, backup, restore or release change.
6. Recovery after PSMS/host restart reconstructs durable desired/operation state and refreshes observations. Host-local supervision follows explicitly authorized policy, not speculative destructive repairs; if disconnected, existing native server may continue while management state becomes unknown. A shared dependency cannot be stopped merely because one user-facing deployment stops.

A scheduler, crash monitor, and automation trigger use the same operation and policy path as manual actions. Maintenance jobs evaluate current scope and state at run time; preauthorized policies must be limited to known non-destructive effects with bounded conditions. No uncontrolled auto-upgrade, destructive retention, reset or implicit public exposure. Operator can inspect actions and conflicts. Cross-host lock/lease implementation and offline scheduling semantics are review decisions; do not promise exactly-once effects.

## 7. Persistence, recovery and independent operation

A backup is a manifest of actual data scope, generation, dependency versions and consistency evidence. A separate verified restore record records target isolation, outcome and game-native checks. Explicitly capture shared auth/transfer stores, custom overrides/local schemas, DB transaction/log dependencies, mod content and credentials only through authorized encrypted backup handling; PSMS source Git does not hold them. Separate backups of correlated resources may not constitute an acceptable consistency set. Test recovery into a separate target with compatible packages, original data retained, network isolation and known identity; verify loading/auth/join and required state before promotion. Client-owned, external-only and transient state have reported recovery limits. Retention previews dependencies and protected last recovery points; preserve recorded generation relationships. No delete-original-by-default and no assumed downgrade after conversion.

PSMS should register already-running native deployments without taking ownership, read-only inspect with operator consent, distinguish adopted vs unmanaged resources, and transition to managed effects only after explicit verification and adoption. Preserve actual user path/layout and historical artifacts; source code, game packages, runtime data, backup and PSMS metadata have separate boundaries. Existing Realm Control code remains evidence; whether to reuse or replace portions is deferred to actual reconciliation and design approval.

## 8. OS and security model proposal

Management on Linux and Windows must give equivalent *management intent* behavior conditional on each discovered profile. Game host native Windows, Linux, compatibility layer, container or remote runtime are distinct capabilities. Support local/native and optional remote-host paths without requiring a cloud account. A local-only installation must be possible where the selected native server allows it; some games require external network/backend access and PSMS cannot remove such dependency.

Separate PSMS operator authority, host execution identity, game admin roles, player identities and external service tokens. Deny-by-default effects and explicit approval for public endpoints, secrets, elevated access, destructive state mutations and untrusted code. Scope remote execution to registered identity, action, resource and time; authenticate/encrypt control transport; no broadcast admin console, arbitrary shell/SQL injection, remote untrusted binary installation or unredacted logs. Native protocols may lack security; keep them local or protect transport under a reviewed provider model, or mark unavailable. Preserve privacy by limiting logs, metrics and retention to operator-approved purpose; game accounts and player secrets do not belong in the public catalog or repo. No reliance on author account for public use. Threat model, key storage, access delegation, signed/trusted profile distribution and sandbox details remain to be designed and tested.

## 9. Alternatives and decisions still open

| Decision | Proposed direction and tradeoff | Owner review / evidence needed |
|---|---|---|
| Generalization | Native capability contributions vs rigid universal game configuration. More profile work, less false equivalence. | Review responsibility boundaries and explicit unknown behavior. |
| Deployment topology | Logical modular control plane vs mandatory distributed microservices or game-specific monolith. Keeps simple local operation while supporting remote placement. | Choose implementation packaging after first-cohort reconciliation; evaluate footprint. |
| Execution | Local execution boundary and optional authenticated remote capability; not unattended unrestricted SSH/shell. More permission and failure-state work. | Review trust, scope, Windows/Linux provisioning, host supervision, reconnection, firewall egress. |
| Persistence model | Registry of resources and consistency relations; no common game database schema. More metadata and validation required. | Review recovery scope, store technology, transactions, lease/fencing and operation audit durability. |
| Management interface | Common action/status semantics and accessible profile-specific form/diagnostic contributions; omit unsupported features. | No framework/UI layout selected. Review interaction model and accessibility. |
| Release policy | Authorized acquisition plus explicit staged changes, not bundling proprietary materials or default unattended updates. | License/dependency review and offline cache/retention policy. |
| First integration cohort | Owner previously chose AzerothCore and LandSandBoat; use different topology/persistence evidence to challenge the design, not define it. | Reconcile actual installations and historical Realm Control only after approval; no installation or runtime changes here. |
| Other profiles | Preserve all original records; no obligation to implement all at once. Extend native providers after exact version/host/client validation. | Review conditional capability, negative tests, PS3 discovery scope separately when requested. |

No language, UI toolkit, DB engine, API wire format, process supervisor, container runtime, host agent binary, filesystem layout, network protocol or release mechanism is selected. Versioned operation/profile schemas, security threat model, scheduling semantics, dependency cycle handling, resource discovery/adoption and atomic acceptance criteria are next design detail questions, not implemented features.

## 10. Review gate

This architecture routes all 1,623 original grouped requirements to a proposed lead responsibility, supplements with cross-responsibility review hints, preserves all 41 topics and explicitly considers 23 profiles and 26 conflict cases. The routing is **not** deduplication into final atomic requirements, an exhaustive subclause allocation or a pass of any native behavior. Every row is proposed / native validation pending. The [design trace](PSMS-DESIGN-TRACE.md) explains the mapping algorithm, limits and review workflow; the [boundary review](PSMS-DESIGN-BOUNDARY-REVIEW.md) converts the profile and conflict evidence into architecture review scenarios.

**Only next step:** owner reviews the proposed architecture, accepts/revises the boundaries and identifies unresolved requirements. Do not implement or adopt a legacy architecture before approval. If revisions are necessary, preserve this proposal in history and update the trace/coverage rationale. After owner acceptance, proceed one authorized step at a time.
