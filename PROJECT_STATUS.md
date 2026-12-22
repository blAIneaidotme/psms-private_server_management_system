# PROJECT_STATUS — private_server_management_system

Reviewed: 2026-12-16.

## Current design direction — requirements discovery

Owner direction: PSMS is a multi-game server-management hub; the historical Realm Control implementation is evidence, not the accepted architecture. First discovery pass completed: [AzerothCore capability inventory](docs/requirements/AZEROTHCORE-CAPABILITY-INVENTORY.md), consisting of 34 **proposed** grouped capabilities (18 common candidates, 7 optional reusable candidates, 9 AzerothCore-specific candidates). Second independent discovery pass completed: [ARK capability inventory](docs/requirements/ARK-CAPABILITY-INVENTORY.md), consisting of 38 **proposed** grouped capabilities (17 common candidates, 11 optional reusable candidates, 10 ARK-specific candidates). Separate ASE/ASA profiles, persistent maps, shared transfer data and cluster recovery are explicit. Source evidence is documentary; no ARK installation or runtime was tested. Classifications remain tentative until Killing Floor 2 and other selected platform discovery, comparison and owner review. No architecture, adapter contract, data model, implementation, deployment or legacy promotion approved.

The new repository preserves the old Git history. Local user-supplied dashboard hash inventory identified five distinct versions, four not yet in the repository; source bundle contents remain pending transfer, inspection and reconciliation. Neither source discovery nor requirements discovery certifies the current runtime.

## Realm Control recovery — historical ingestion

PSMS now owns the blAIne Realm Control AzerothCore management hub; ExosWoW owns gameplay modules, addons, and mechanics. See [integration boundary](docs/integrations/PSMS-EXOSWOW-BOUNDARY.md).

- Original governance, requirements, architecture, decisions, build/manifests and run/validation evidence: 132 selected distinct path/version records (100 paths), from original main and recovered branch, pinned by commit and blob.
- Reconciled controller/clone installers, dashboard and Steam launcher revisions, deployment requirements and evidence captured as historical derivatives. November v5.1.0 controller assembled from overlapping user-pasted output (427 lines, syntax checked), plus historical systemd unit definitions and partial dashboard evidence.
- Samsung archive: 104 source-file occurrences / 40 unique SHA-256 payloads. RUN-0006: **31/31** recovered from 3 complete byte-identical staging sets. 29 in-scope staging payloads including all three conceptual schemas preserved exactly in PSMS; 2 gameplay concept examples retained as private evidence only. 9 distinct local implementation/launcher payloads recovered, including five controller versions, two clone revisions, actual 31,594-byte July dashboard, desktop file; duplicates mapped, no loss of distinct versions. Private Steam shortcut identifiers redacted where identified. Source archive remains private.
- All nine shell occurrences pass Bash syntax; recovered dashboard Python AST parses; all actual recovered YAML parses safely. No behavioral, live-service, schema semantics, deployment or restore test performed here.
- Historical S0 scaffold design and later operational prototypes are not evidence of production-grade authorization or generalized framework completion.

[Recovery report](adapters/azerothcore/realm-control/recovery/RECOVERY-REPORT.md) · [RUN-0006 register](adapters/azerothcore/realm-control/recovery/RUN-0006-INVENTORY.json) · [Archive manifest](adapters/azerothcore/realm-control/recovery/SAMSUNG-ARCHIVE-MANIFEST.json) · [Provenance](adapters/azerothcore/realm-control/recovery/PROVENANCE.json) · [Deployment evidence](adapters/azerothcore/realm-control/recovery/DEPLOYMENT-EVIDENCE.md).

## Next work and authority

1. Ensure the PSMS clone and private original recovery archive are on WD5T as authoritative development; retain the Samsung originals and do not touch the independent internal stable deployment.
2. Recover WD/uncommitted August shared-auth dashboard changes and current internal originals, including full later realm_web.py, controller, service definitions, launchers, tests and backup/validation evidence. Reconcile against recovered versions and record source hashes. No claim that latest local code was captured.
3. Continue independent requirements discovery with Killing Floor 2 before the comparative capability classification; no generic models, adapter contracts or architecture selected. Preserve legacy source as evidence; treat reuse, replacement, or rejection as a later explicitly reviewed decision. Preserve selective lifecycle, shared auth isolation and stable deployment constraints.
4. ExosWoW independently owns gameplay defects and feature development. Do not execute archived scripts, force a current release or startup, expose management publicly or migrate databases as part of historical ingestion.

## Verification scope

Static source-history, uploaded archive and provenance reconciliation; original sources unchanged. No direct access to the Steam Deck drive or services. No runtime/deployment mutations or production readiness certification. Generalized architecture remains early-stage; recovery is not equivalent to implementation.


---

## Ecosystem role and current direction — 2026-12-22

### PSMS's responsibility

The Private Server Management System (PSMS) is the **private game-server infrastructure and operations project**. Its job is to acquire, build, configure, deploy, launch, monitor, back up, recover, update, and administer private-server environments across supported games.

PSMS owns server processes, runtime/build artifacts, server configuration, databases, backups, realms and instances, host/resource monitoring, ports, lifecycle operations, and infrastructure administration. It does not own AI companion identity, personality, memories, relationships, tactical decisions, or character autonomy.

PSMS is independent of CompAInion Game Substrate (CGS). CGS is the separate AI-character intelligence and gameplay-control project. PSMS should remain fully usable without CGS; CGS should be able to work with supported external game environments without requiring PSMS. If integration is useful, PSMS may eventually expose a narrow, versioned environment descriptor or operational interface (for example, game/realm/instance identity, endpoint, availability, health, and explicitly exposed capabilities). That interface is a design candidate only: no sidecar, event bus, message broker, or mandatory CGS runtime dependency is established or approved here.

Project Continuity Manager (PCM) is a third, independent, out-of-band developer utility. Its sole scope is Codex transcript/session continuity across accounts and sessions. It is not part of PSMS, does not manage servers, and has no runtime integration with PSMS. PCM currently exists as a local Phase 1 prototype and has no established Git repository.

### Current scope and development state

PSMS began with AzerothCore/Realm Control recovery and is being generalized into a multi-game private-server management platform. The legacy Realm Control implementation is valuable historical and operational evidence, but it is not automatically the architecture for the generalized platform. Gameplay modules, addons, companion behavior, and AI character mechanics belong to their respective game/CGS projects rather than PSMS infrastructure management.

Current game/environment work recorded in the wider project includes:

- **FFXI / LandSandBoat:** a local private-server environment has been acquired, built, and operated with database and game services. The environment has supported the FFXI companion-control and Trust research work. This is evidence of a working local FFXI environment, not proof that the generalized PSMS multi-game adapter/control plane is complete.
- **FFXIV / Kawari:** a local modern FFXIV server environment has been acquired and brought through initial local authentication/setup and client connection. This is an experimental server environment, not a production-ready PSMS adapter or complete game service.
- **AzerothCore / WoW:** retained as an important legacy Realm Control recovery target and an intended private-server management target. Historical management prototypes and recovered artifacts are documented; current generalized PSMS runtime status must be verified separately.

The repository's current committed status still records cross-game requirements discovery, historical AzerothCore recovery, and the absence of an approved generalized adapter architecture. Local server acquisition/build/runtime progress should not be confused with completed reusable PSMS product features. Verify current local processes, files, branch, commit, and service health before making operational claims or changes.

### Relationship to CGS

The intended boundary is:

| Concern | Owner | Boundary |
|---|---|---|
| Server installation/build/runtime | PSMS | PSMS owns server artifacts and processes |
| Server configuration/database/backup | PSMS | CGS does not write directly into PSMS stores |
| Realm/instance lifecycle and health | PSMS | CGS may consume a limited status/endpoint descriptor if authorized |
| Companion identity/personality/memory/relationships | CGS | PSMS does not model or persist companion minds |
| Character capabilities/tactics/formation/autonomy | CGS | PSMS does not make gameplay decisions |
| Game action and character outcome | Game/server, observed through CGS adapters | Server-confirmed outcomes remain authoritative |
| Codex transcript/session continuity | PCM | Out-of-band developer tooling only |

Account provisioning and credentials require a later explicit contract. PSMS may own infrastructure account records or secure credential references where those are part of server administration; CGS should receive only the minimum authorized character/session binding it needs. Never place raw infrastructure credentials in companion memories or ordinary profile data. The exact ownership of game-account provisioning versus companion-to-character association remains to be specified per game.

### Current architectural work

The current ecosystem activity is a read-only reconciliation of PSMS, CGS, and PCM using four independent model reviews (Claude, Gemini, Qwen, and Grok). The objective is to compare proposals against actual repositories, local implementation evidence, tests, and operating constraints before approving any redesign.

Proposals such as a generic adapter registry, host sidecar, REST/gRPC service, event bus, environment descriptor, credential vault, and direct server-event integration are research candidates, not current implemented PSMS capabilities. Prefer the smallest interface justified by real CGS requirements. Do not add a message broker or server-side agent merely because a model suggested one.

### Immediate PSMS priorities

1. Preserve the distinction between the working local game-server environments and the still-evolving generalized PSMS architecture.
2. Continue comparative requirements discovery across selected server families and reconcile it with the recovered AzerothCore Realm Control artifacts.
3. Define the minimal PSMS–CGS boundary only after the CGS information needs and PSMS operational model are independently audited.
4. Keep lifecycle, database, backup, and credential operations under PSMS authority; keep gameplay intelligence and companion behavior in CGS.
5. Verify the active repository branch, commit, worktree, and current runtime evidence before implementation or operational changes.

This update clarifies PSMS's role in the three-project ecosystem. It does not approve a final adapter architecture, sidecar, event bus, credential-vault implementation, or CGS integration contract.
