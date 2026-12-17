# ARK capability discovery — proposed server management requirements

**Date:** 2026-12-16  
**Status:** Independent discovery draft; no implementation, architecture, hosting topology, or integration selected.  
**Scope:** Self-hosted private dedicated servers for ARK: Survival Evolved (ASE) and ARK: Survival Ascended (ASA). Separate editions and release/runtime profiles are evaluated rather than presumed interchangeably compatible. ARK: Survival of the Fittest, other derivatives, and managed hosting provider integrations are outside this initial discovery unless explicitly selected later.

## 1. Discovery method and boundary

The objective is to identify what an operator would need to manage ARK effectively on the same PSMS platform as other games. Requirements are derived from ARK's published dedicated-server configuration and operating practices, not by porting an AzerothCore architecture or attempting to reproduce another server manager's interface.

Owner direction remains requirements-first, game-independent, self-hosted management. No user's ARK deployment, saved world, entitlement, machine capacity, mod set, hosting provider, operating system, or preferred edition was supplied or validated for this pass. All requirements are candidates, including those with documented native support. A documented game command or setting does not establish that it is available in every edition/build, safe to automate, or approved for PSMS.

Classification for later comparison:

- **C:** Candidate game-independent management capability (provisional).
- **O:** Optional reusable capability, only offered if the selected server profile supports it and its use is validated.
- **A:** ARK-specific capability, rule or edition distinction; any broader abstraction is deferred until cross-game comparison.

Basis: **D** = documented underlying feature or operational fact; **I** = proposed requirement inferred from that evidence; **P** = design/operating-policy candidate requiring owner decision. The row describes an outcome, not a guaranteed implementation.

## 2. Independently observed edition and deployment differences

| Dimension | ARK: Survival Evolved (ASE) | ARK: Survival Ascended (ASA) |
|---|---|---|
| Dedicated Steam tool | App 376030 | App 2430930 |
| Server platform metadata at review | Windows and Linux listed | Windows listed; no native Linux server launch option identified in inspected metadata |
| Server program identity | ShooterGameServer family | ArkAscendedServer.exe |
| Mod discovery/distribution | Steam Workshop for the Steam edition | CurseForge ecosystem; platform-specific availability and premium-mod entitlements matter |
| Player identity | Steam and Epic-specific identifiers are documented | Epic Online Services identifiers are documented |
| Configuration interface | Launch options and INI files; ASE-specific flags/settings and data layouts | Launch options and INI files; some flag syntax, settings, identifiers, map names and save layouts differ from ASE |
| Operational implications | Validate exact edition, client storefront, mods and target host | Independently validate OS/runtime, client platforms, mod entitlement, discovery, commands and backups |

Sources: B1–B6, B8. Steam metadata is release-specific evidence, not a host acceptance test. For ASA, a Linux compatibility-layer or container packaging experiment is unapproved and would require separate verification of runtime, networking, mod handling, resource usage, licensing, updates and recovery. A Linux Steamworks redistributable depot does not prove a native ASA Linux server binary. SteamOS support is not inferred from the fact that SteamCMD itself can run on Linux.

ASA's published Steam dedicated-server EULA is personal-use scoped (B9). Do not infer authorization for commercial hosting, rental, resale, premium mod redistribution, or every cross-platform combination. Confirm the applicable terms and entitlements before deployment. This is an engineering boundary, not a legal opinion. Publisher and mod-platform guidance can change; avoid relying on older exclusive-hosting marketing to decide current self-hosted technical compatibility.

No exact hardware minimum or concurrent-map capacity is asserted for the user's Steam Deck, Dell, or other devices. Obtain measured host and world-specific resource evidence before admitting a workload.

## 3. Foundational operator requirements (10)

| ID | Type | Desired capability | Observable acceptance signal | Basis / evidence |
|---|---|---|---|---|
| ARK-01 | A | Edition and supported runtime identity | Operator can distinguish ASE from ASA; inspect exact app, build, runtime/OS, executable and compatibility profile. Wrong-edition installation, save loading or command dispatch is rejected. | D/I: B1, B2, B3 |
| ARK-02 | C | Install and acquire approved server build | Select a supported server distribution, target and version/branch where available; report acquisition progress, integrity and actual build. Authenticate only when needed; installed does not mean playable. | D/I: B1, B2, B4 |
| ARK-03 | C | Server and instance inventory | Identify each independently managed map/session, host, installation, data root, network settings and state; distinguish existing, planned, offline and unknown instances. No assumption that one installation equals one running instance. | D/I: B3, B4 |
| ARK-04 | C | Capacity and storage admission | Show CPU, memory, disk and storage identity/availability; budget app downloads, mod cache, save growth, temporary update space and backup retention. Check measured requirements before adding maps or starting a group. | I: B4, B7 |
| ARK-05 | C | Endpoint and network validation | Inventory game, discovery/query and optional administration endpoints with protocol and purpose for the actual profile. Detect conflicts before start, distinguish firewall/listener visibility from client connection, and never expose a management endpoint as a side effect of gameplay access. | D/I: B3, B4 |
| ARK-06 | O | Session advertisement and joinability | Show server name, selected map, build, expected visibility, supported platforms and observed discovery response where available; validate client join separately when authorized. No reliance on an ASE Steam query format for ASA. | D/I: B4, B10 |
| ARK-07 | C | Layered configuration and observed drift | Identify setting origin, desired versus observed value, supported edition, applicability, restart impact and conflicting overrides. Preserve unrelated/unknown config and keep recoverable revisions; account for files the server itself rewrites. | D/I: B3 |
| ARK-08 | A | ARK gameplay-rule configuration | Present selected supported ARK settings such as mode, rates, difficulty, taming/breeding, gathering, resources, player limits and other administrator-chosen rules with units, constraints, scope and effect. Never apply a wipe/decay reset as a routine profile edit. | D/I/P: B3 |
| ARK-09 | O | Reusable configuration presets | Save, compare and apply named, edition-scoped server profiles with explicit map, rule set and mod compatibility; preview differences and preserve per-instance overrides; reject unknown or invalid fields rather than silently dropping them. | I/P: B3 |
| ARK-10 | C | Protected configuration and credentials | Distinguish join access, administrative authorization and distribution credentials; expose presence/status without secret values; redact logs and generated commands, bound permissions and never publish credential-bearing configuration. | D/I: B3, B4 |

## 4. Running, sustaining and updating servers (12)

| ID | Type | Desired capability | Observable acceptance signal | Basis / evidence |
|---|---|---|---|---|
| ARK-11 | C | Start selected instance | Start only the intended, authorized map/session once prerequisites, version, storage, map, mods and endpoint checks pass. Report in-flight state and do not silently start other maps or install updates. | D/I: B3, B4 |
| ARK-12 | C | Health and readiness evidence | Distinguish process start, loading world/mods, readiness, discovery visibility, playability, degraded state, unexpected exit and unknown state. Treat long load times as observation and require profile-specific evidence, not a fixed success timeout. | D/I: B4, B10 |
| ARK-13 | O | Explicit save and save freshness | Request a supported save operation, observe save completion/freshness and errors where available, and show the last successful save. An acknowledged save request is not proof of a consistent backup. | D/I: B3, B5 |
| ARK-14 | C | Graceful shutdown and emergency termination | Where supported, warn players, complete a save, request orderly shutdown, and verify exit/data state. Forced termination remains a separately confirmed emergency action, with potential data-loss status and follow-up validation. | D/I: B4, B5 |
| ARK-15 | C | Restart and selected batch lifecycle | Preview affected maps, sequence by declared operational policy and capacity, retain individual progress/results, report partial failures, and verify intended services only. No automatic start-all assumption. | I/P: B3, B4 |
| ARK-16 | O | Crash handling and bounded recovery | Detect failure, preserve diagnostics, distinguish deliberate stop from crash, show save risk and last known valid state; any retry/automatic restart uses separately configured limits and authorization rather than repeating forever. | I/P: B4, B7 |
| ARK-17 | O | Maintenance scheduling | Schedule approved backups, warnings, restarts, mod/update windows and checks with target/time zone/intent clearly stated. Handle missed windows, unavailable storage and competing operations; no implicit destructive maintenance. | I/P: B3, B4 |
| ARK-18 | O | Player-facing announcements | Send authorized warnings or operational messages only to selected supported servers; distinguish queued, delivered and unknown status. No claim a particular message mechanism works in both editions without tests. | I/P: B5 |
| ARK-19 | C | Diagnostics, observability and logs | Surface instance-specific startup errors, mod loading, save failures, network/readiness and runtime resource information; preserve source detail with privacy controls, metadata and appropriate retention. | D/I: B3, B4, B5 |
| ARK-20 | C | Version inventory, update readiness and controlled rollout | Distinguish requested, available and installed builds from observed running version. Preview affected servers, shared installation/mod dependencies, downtime, capacity and backup; authorize each rollout and verify launch plus client/mod compatibility. | D/I: B1, B2, B4, B7 |
| ARK-21 | C | Distribution-file verification and repair | Diagnose incomplete acquisition or corrupted supported installed files; explicitly distinguish verify/repair/reinstall from update. Protect and reconcile customized files and persistent state before repair; report changes and errors. No unsupported guarantee that validation never overwrites user modifications. | I: B4, B11 |
| ARK-22 | C | Release rollback with feasibility check | Record previous build, configuration, mod set and compatible save generation. Permit rollback only when compatible artifacts and recovery procedures actually exist; report inability to retrieve an old version or reverse a save conversion. | I/P: B3, B4, B7 |

## 5. Mods, player administration and controlled console (6)

| ID | Type | Desired capability | Observable acceptance signal | Basis / evidence |
|---|---|---|---|---|
| ARK-23 | A | Edition-specific mod source and entitlement | Identify ASE Workshop versus ASA CurseForge artifacts in their own namespaces; report source, author, availability, platform/storefront and applicable entitlement. No automatic translation of IDs or reuse of proprietary assets or premium entitlements. | D/I: B3, B6, B8 |
| ARK-24 | O | Ordered mod and map dependency manifest | Record intended and observed mods/maps, supported version evidence, order, dependencies and required client compatibility. Detect missing content and unsupported combinations before launch. A remote provider's latest listing is not proof that an installed file matches. | D/I: B3, B6, B8 |
| ARK-25 | O | Controlled mod installation, update and removal | Stage and review proposed changes with disk/download estimates, affected instances, licensing and save-risk impact. Preserve previous artifact evidence and save state; validate loaded content and clients, and refuse to assume unsafe removal can simply be undone. | D/I: B3, B6, B8 |
| ARK-26 | O | Player/session visibility | Where supported, show player count and connection state without disclosing private identifiers or historical player records to ordinary viewers. Query, observed game response and cached data have distinct freshness and reliability. | D/I: B5, B10 |
| ARK-27 | O | Bounded player access and moderation | Where supported, expose allowlist, ban/unban, kick, administrative roles and access-policy controls only with appropriate permissions and evidence. Map IDs using the supported edition/storefront identity type, validate targets and minimize personal data retained. | D/I: B3, B5 |
| ARK-28 | O | Authorized game administration channel | Discover whether the target supports authenticated in-game administration and/or a suitable remote command channel. Provide approved, typed actions and diagnostics with bounded input, permission, risk, timeout and results. RCON support and exact behavior require per-edition/build testing; no raw RCON or unrestricted shell exposed directly to the public. | D/I: B3, B5 |

Configuration of supported gameplay rules and administrative operations is a legitimate server-management surface. It does not authorize distributing or recreating proprietary maps, characters, game content, client assets or arbitrary modification of survivor/tribe state.

## 6. Persistent worlds, backup and recovery (4)

| ID | Type | Desired capability | Observable acceptance signal | Basis / evidence |
|---|---|---|---|---|
| ARK-29 | A | Persistence-scope inventory | Identify each map/world save, related survivor/player and tribe data, settings, relevant mod/dependency evidence, and any separately located shared cluster transfer data. Capture edition-specific save layout and ownership; never assume a database service or one directory covers every required file. | D/I: B3, B4 |
| ARK-30 | C | Consistent backups and retention | Construct a target-scoped backup manifest with in-scope persistence, configuration, compatibility metadata, required shared state, consistency boundary, checksum and retention. Coordinate save/quiescence as validated; detect stale mounts, failed saves and insufficient space. Do not rely solely on native rolling save backups. | D/I: B3, B4, B5 |
| ARK-31 | C | Restore to a compatible target and validate recovery | Preview target and affected scope, preserve existing state, restore a coherent set through an approved procedure, then check load/readiness, expected map, player/tribe integrity where authorized, and relevant mod/transfer compatibility. Distinguish integrity verification from an actual tested restore. | I/P: B3, B4 |
| ARK-32 | C | Copy, clone, migrate or remove with protected originals | Validate destination identity, edition, paths, ownership, space, ports, configuration and map/save/mod compatibility; copy rather than delete the original during migration by default. Destructive removal, world reset or edition conversion is a separately authorized operation. | I/P: B3, B4 |

A source may describe backing up a standard Saved directory; PSMS must not convert this into a universal live-copy procedure. Shared transfer storage can be elsewhere, a running server can write concurrently, and changed build/mod/data formats can invalidate an otherwise intact backup.

## 7. ARK-specific cluster and cross-map management (6)

ARK's multi-map cluster is not synonymous with a shared authentication service, one monolithic world or automatic sharing of all player state. Documented dynamic transfers require compatible cluster configuration and shared transfer storage (B3). Transfer records may be at risk when a map, network share or destination becomes unavailable. The following capabilities respond to those domain-specific requirements; generalization is deferred.

| ID | Type | Desired capability | Observable acceptance signal | Basis / evidence |
|---|---|---|---|---|
| ARK-33 | A | Cluster registration and map membership | View intentional cluster identity, participating maps, actual membership/configuration and each map's independent lifecycle. Detect ambiguous or reused identities, visible-but-not-functional partners and unexpected outsiders. Do not infer association merely from similar server names. | D/I: B3 |
| ARK-34 | A | Shared transfer-storage identity and consistency | Identify actual authorized shared transfer-store paths/storage identities, permissions and availability independently of map-local state. Validate that intended cluster members resolve to the correct shared store, not merely matching cluster names or separate directories. | D/I: B3 |
| ARK-35 | A | Transfer policy and compatibility | View and review supported restrictions covering survivor, item and creature uploads/downloads, expiration and eligibility. Detect conflicting cluster policies and incompatible versions/mods. Initiating or changing transfers is not a default infrastructure control; game rules remain authoritative. | D/I: B3 |
| ARK-36 | A | Cross-host cluster validation | If requested, validate shared-store reachability, isolation, permissions, network failure behavior, write/restore consistency and actual transfers across selected hosts. Treat remote/shared storage as a failure domain; no claim cross-host operation is validated by a local cluster. | D/I/P: B3 |
| ARK-37 | A | Cluster-aware lifecycle and update coordination | Preview the impact of an offline member, maintenance/update window, incompatible build/mod changes or unavailable transfer storage. Coordinate authorized operations without implicitly starting every map, deleting transfer data, or leaving unsupported transfer paths advertised as healthy. | I/P: B3, B7 |
| ARK-38 | A | Transfer-state preservation and cluster recovery | Identify map-local backup generations and corresponding shared transfer-state evidence; evaluate hazards of restoring one map independently, stale snapshots, duplicate/lost survivor or item state and interrupted transfers. Test recovery in isolated scope before claiming cluster-level recovery. | I/P: B3, B4 |

Conceptual operator scenario (not a selected topology): two dedicated map instances may each have their own save/configuration state while participating in one explicitly configured cross-map transfer domain. A third server with the same display name or cluster label but a different backing directory is not necessarily a functioning member. Show membership, data scope and readiness separately.

## 8. Requirements lessons for the eventual cross-game comparison

This is not yet a comparison matrix, merged vocabulary or proposed system architecture.

- **Identity must include an edition and runtime support profile.** ARK has two materially different current dedicated-server products. A game name alone is insufficient to select binaries, command compatibility, data paths, mods, or client support.
- **Installation and instance are distinct.** Multiple sessions may share files but not necessarily configuration or persistence. Changes to a shared installation can affect more than one selected instance.
- **Operational state and actual joinability differ.** Process availability, world loading, game discovery, administration reachability and player connection are separate signals.
- **Persistence has independent and shared scopes.** Map-local data and cluster transfer state must both be represented in recovery plans; a single generic save-directory assumption is unsafe.
- **Graceful lifecycle requires data-aware steps.** Explicit save evidence, orderly termination, forced-stop exceptions, coordinated backup and compatible restoration are separate capabilities.
- **Distributor, release, mod provider and player identity vary.** Steam tool identity does not imply Steam Workshop compatibility or Steam-only account identity.
- **Native feature availability is narrower than PSMS capability vocabulary.** An integration can manage a process without implementing remote-console control, a cluster, cross-platform mods, automatic recovery or dynamic configuration.
- **No deployment choice yet.** No server acquisition, installation, live command, migration, config change, paid content purchase or remote access has been performed. No proposed operation is authorized by this document.

Open owner decisions include intended edition(s), preferred game/server profiles, number of concurrent maps, whether cross-map travel is desired, required rule controls, moderation/console scope, target hosts, mod expectations and acceptable backup/maintenance policies. These are requirements decisions, not reasons to prematurely select an architecture.

## 9. Source evidence and limitations

Reviewed 2026-12-16. Facts in the edition table and operational evidence are paraphrased; rows express PSMS candidate outcomes, not source-vendor guarantees. No external server manager was installed or copied.

- **B1:** [ASE dedicated server Steam app metadata (376030)](https://steamdb.info/app/376030/info/) — distribution and listed OS profiles; SteamDB is a third-party metadata mirror.
- **B2:** [ASA dedicated server Steam app metadata and launch configuration (2430930)](https://steamdb.info/app/2430930/config/); [LinuxGSM native Linux support discussion](https://github.com/GameServerManagers/linuxgsm/issues/4905) — Windows executable and current native-platform limitation. The discussion is secondary corroboration, not publisher support.
- **B3:** [ARK Official Community Wiki: server configuration](https://ark.wiki.gg/wiki/Server_configuration) — launch options, edition-specific settings, INI configuration, moderation identifiers, save behavior, cross-ARK transfer, cluster configuration and shared storage. Community documentation; not a tested command contract. [Configuration cross-ARK transfer section](https://ark.wiki.gg/wiki/Server_Configuration#Cross-ARK_Data_Transfer).
- **B4:** [ARK Official Community Wiki: dedicated server setup](https://ark.wiki.gg/wiki/Dedicated_server_setup) — SteamCMD acquisition, multiple servers, network and setup notes, backup and troubleshooting. Some examples describe the ASE server; validate actual ASA-specific behavior independently.
- **B5:** [ARK Official Community Wiki: console commands](https://ark.wiki.gg/wiki/Console_commands) — examples of save, shutdown and administrative functions. Per-edition/build support, safe delivery and postconditions must be independently tested.
- **B6:** [ARK: Survival Evolved Steam Workshop](https://steamcommunity.com/workshop/browse?appid=346110) and [ARK: Survival Ascended CurseForge catalog](https://www.curseforge.com/ark-survival-ascended) — distinct content-provider ecosystems.
- **B7:** [Official ARK: Survival Ascended server patch notes](https://survivetheark.com/index.php?%2Fforums%2Ftopic%2F773786-asa-server-patch-notes-server-v10119-updated-12122026%2F=) — release-specific changes and settings indicate the need for version-aware validation; no immutable latest-version assumption.
- **B8:** [Studio Wildcard moderation guidelines on CurseForge](https://support.curseforge.com/support/solutions/articles/9000232898-moderation-guidelines-for-ark-survival-ascended); [CurseForge premium mod licensing and storefront FAQ](https://support.curseforge.com/support/solutions/articles/9000236142) — platform-specific content availability and entitlement constraints. No license is assumed transferable.
- **B9:** [ARK: Survival Ascended Dedicated Server EULA on Steam](https://store.steampowered.com/eula/2430930_eula_0) — personal-use scope, subject to current applicable terms.
- **B10:** [ARK Official Community Wiki: server browser protocol](https://ark.wiki.gg/wiki/Server_Browser) — described ASE query/discovery fields; do not assume compatibility with ASA.
- **B11:** [SteamCMD file validation operational reference](https://www.gamezservers.com/guides/steamcmd-app-update-validate-explained) — secondary reference for the risk of overwriting modified distributed files. The Valve Developer Community SteamCMD documentation URL could not be retrieved in this discovery session, so exact tool behavior and flags require primary-document verification and offline validation before any implementation.
- **Project context:** [PSMS README](../../README.md), [AzerothCore discovery inventory](AZEROTHCORE-CAPABILITY-INVENTORY.md) (for later comparison only), and [project status](../../PROJECT_STATUS.md). No ARK-specific user operation history or direct machine deployment evidence was provided in this pass.

**Discovery result:** 38 grouped capability candidates (17 common, 11 optional reusable, 10 ARK-specific). Classification remains provisional pending KF2 discovery, additional selected titles, independent comparative review and owner approval.
