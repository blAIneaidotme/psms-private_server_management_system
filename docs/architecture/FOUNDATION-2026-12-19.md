# PSMS foundational architecture — 2026-12-19

Status: proposed architecture; owner-directed initial development targets are LandSandBoat and AzerothCore, with persistent AI companions explicitly in scope. This supersedes the earlier proposed development ordering, not historical evidence or remaining discovery. No implementation or runtime validation is claimed.

## Boundaries
PSMS owns infrastructure lifecycle, host management, account and session administration, configuration, assets, backups, monitoring and audit. Realm Control is historical AzerothCore management evidence, not automatically promoted. ExosWoW retains gameplay modules, addons and mechanics. Game servers remain authoritative for gameplay. Local AI inference is an optional external provider; normal server management must work without it.

## Logical subsystems
S01 Core registry and models; S02 host and resources; S03 game adapter framework; S04 lifecycle; S05 accounts and identities; S06 characters and sessions; S07 configuration and assets; S08 database backup and recovery; S09 monitoring; S10 security and audit; S11 dashboard/API; S12 companion management; S13 gameplay adapter framework; S14 AI memory and experience; S15 party coordination; S16 scheduling and automation. IDs and decomposition are proposals, not fixed service boundaries.

## Shared model candidates
Host, GameProfile, Deployment, Service, RealmOrWorld, Account, Character, Session, Capability, Operation, Backup, AgentIdentity, AccountBinding, ControlLease, Policy, Observation, ActionIntent, ActionResult and ExperienceRecord. Native identifiers must be scoped by deployment and game; shared authentication and realm-local state must be represented independently. Unsupported capabilities must be explicit. Linux and Windows host support is a design requirement.

## Companion design
Persistent game-independent agent identities may bind to distinct normal-player accounts and characters in multiple games. Preserve separate game-specific memory and authoritative character state. One active controller per session; expiring control leases, human takeover, pause and emergency stop. Shared reasoning and tactical coordination may delegate to deterministic movement, combat and healing controllers. Gameplay execution is separately authorized from administrative operations. No GM, arbitrary SQL or shell access for companions. Credentials remain outside model prompts, memory and Git. Spending, trades and item disposal require bounded policies. Record observations, decisions, action results and progression. Respect game-specific party sizes (FFXI six, WoW five), mechanics and capability differences. Client-based versus supported server-side execution remains unselected; benchmark resources and verify interfaces before choosing. CICS integration is optional.

## Development sequence
1. Read-only inventory of current FFXI and WoW deployments, including services, versions, paths, databases, ports, account boundaries and backup evidence; redact secrets. Reconcile recovered Realm Control without executing archived scripts.
2. Compare both inventories with existing cross-game research; define versioned minimal registry and capability contracts. No premature universal schema.
3. Implement read-only adapters and health reporting against both deployments; validate independently.
4. Add bounded lifecycle operations, audit and verified backup/restore in isolated environments before live mutations.
5. Add account/character/session registry and one separate normal-player companion account; no AI control yet.
6. Prototype observation-only companion, then bounded gameplay actions in a test environment; measure client/session resource costs and verify human takeover.
7. Expand to persistent memory, party coordination and additional games.

## Acceptance for first milestone
Both deployments registered without changing running services; native identities and shared dependencies correctly represented; read-only health and version evidence collected; no secrets committed; existing stable deployments untouched. Owner-reported playable servers are not independently verified by this document.

## Open decisions
Runtime topology, implementation language, database and UI framework, exact adapter API, AI execution transport, memory store, model provider, account provisioning, resource budgets, and final subsystem names remain open. Preserve previous discovery and source history. No empty directory scaffolding or production changes are required for this proposal.
