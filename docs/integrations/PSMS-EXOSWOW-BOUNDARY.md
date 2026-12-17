# PSMS ↔ ExosWoW integration boundary

**Owner direction, 2026-12-16:** PSMS is the canonical AzerothCore management hub, under the broader blAIne umbrella, and is authoritative for the control plane. ExosWoW is authoritative for gameplay modules, client addons, mechanics and original gameplay feature packages. This supersedes the earlier proposed ExosWoW monorepo control-plane placement only; source history and separate gameplay authority remain intact. No live cutover implied.

| Responsibility | PSMS | ExosWoW |
|---|---|---|
| Host/instance inventory, health, metrics and logs | Owns adapter and dashboard | Publishes relevant compatibility/status signals |
| Lifecycle, shared auth, Docker/host, bounded configuration, backup/restore, deployment release and rollback | Owns governed operations and evidence | Supplies compatible artifact releases, pins and constraints |
| Realm setup and cloning | Owns provisioning and infra isolation; explicit approval for destructive or cross-realm data operations | Owns module gameplay semantics and character eligibility/compatibility policy |
| Module/client addon source, custom mechanics, gameplay database migrations | Tracks version/manifest and applies approved releases through governed adapter; no gameplay logic | Owns implementation, schema evolution, tests, licensing, compatibility and gameplay authority |
| Client launch/profile selection | Owns optional local launch orchestration and profile/manifest selection; no proprietary client assets | Owns addon/client compatibility manifests and feature package content |
| Incidents | Owns infra health, configuration parity and backup evidence | Owns gameplay diagnosis/repair; consumes bounded evidence without handing PSMS unrestricted gameplay authority |

## Interface contract (proposed for engineering; no implemented API implied)

ExosWoW publishes immutable release and compatibility manifests: artifact/version and source commit, core/module pins, license/provenance, supported realm/profile, requirements, migrations and rollback conditions, checksums and validation evidence. PSMS registers exact pins, observes runtime and expected/actual drift, verifies compatibility, constructs a typed operation request, proposes changes and records results. It does not reinterpret gameplay rules, write an arbitrary game DB or modify module code. ExosWoW does not own lifecycle commands, host credentials or engine sockets; it requests bounded management operations and consumes typed state/evidence.

The historical broker defines separate realm/container/database/host contexts and risk classes; validate identity, target, compatibility, state, permission, input, preview, approval, result, and postcondition/rollback evidence. Reject unresolved or stale operations. Local-only read-only first; historical later prototype reached lifecycle actions, but no proof of complete broker/auth/schema enforcement. Browser receives no raw Docker socket, unrestricted shell, root/database credentials or arbitrary writes. Internet-facing management is not authorized. Public gameplay ingress is isolated and cannot grant management authority.

Shared auth supports a common login only; character/world DBs remain per realm. Clone/migration and account/character portability are explicit, compatibility-governed operations, not incidental shared state. Stable internal deployment separate from WD5T authoritative development. Copy only, no source deletion; no automatic all-realms start or live change during this ingestion. Keep old versions and license provenance.

## Delivery status

Historical source and evidence ingested into [Realm Control](../../adapters/azerothcore/realm-control/README.md). A generalized adapter contract, runtime enforcement, current dashboard integration and test coverage still require engineering and validation. Neither gameplay implementation nor service changes authorized by this record.
