# PSMS — Conan Exiles capability inventory

**Observed:** 2026-12-17. **Status:** Completed grouped documentary platform discovery for Conan Exiles Legacy and Enhanced; implementation, binary inspection, actual deployment and operational certification not performed.

## Scope and product boundary

The platform under examination is Funcom's official dedicated server distribution, not a reimplementation of its game or distribution of its proprietary assets. Investigate Legacy (UE4) and Enhanced (UE5) separately within one owner-selected game-family target. The owner requires PSMS to operate from Linux and Windows and intends one active game deployment personally, while other operators may run concurrent instances. Do not select any host, adapter architecture, container system, server mod, middleware or implementation priority from this evidence. Do not install clients or game packages in Git. The settings/command enumeration is separately preserved in [CONAN-EXILES-CONFIGURATION-CATALOGUE.md](CONAN-EXILES-CONFIGURATION-CATALOGUE.md).

## Edition and acquisition evidence

| Boundary | Conan Exiles Legacy (UE4) | Conan Exiles Enhanced (UE5) |
|---|---|---|
| Steam app / branch | 443030 / conan-exiles-legacy | 443030 / public |
| Server build observed via SteamDB | 24269196 (2026-07-28) | 27317456 (2026-12-11) |
| Host | Official Windows; Wine-based compatibility may be considered, not native Linux UE4 proof | Official native Windows and Linux (x86-64 distribution; no ARM-native or macOS claim) |
| Maps | Separate Exiled Lands and Isle of Siptah world/map profiles | Combined world; selected regions may be excluded |
| Save | Exiled Lands game.db; Siptah dlc_siptah.db | game_0.db; first-run conversion from game.db when target absent |
| Conversion | Preserved original needed for rollback | Forward UE4 world conversion, not reverse; Siptah transfer is not whole-map merge |
| Mods | UE4-compatible mods/Workshop versions | UE5-compatible cooked content and changed persistence/identity concerns |
| Clients | Legacy matching branch/client; publisher describes console and other PC storefront boundaries | Steam launch profile; require matching version; no arbitrary self-hosted console compatibility claim |

The dedicated-server Steam application is 443030; client is 440900. SteamDB observations as of this review, not verified downloads: dedicated Windows depot 443031 roughly 4.27 GiB installed / 3.48 GiB download, native Linux 443032 roughly 4.14 GiB / 3.52 GiB; separate redistributables, Workshop content, saves, logs, staging, backups and update headroom are excluded. The base public PC client depot reported approximately 57.73 GiB installed / 49.70 GiB download, not a requirement to deploy either server. Builds/depot size can change. Publisher's 105-to-61 GB Enhanced figure refers to the client, not the dedicated server. Historical vendor server guidance of 8/8/12 GB RAM at 10/35/70 players and 35 GB disk is **not** current Enhanced capacity certification. Measure actual representative world and mod load, concurrent services, player counts, update staging and backup retention on the target hardware before selecting deployment. SteamCMD anonymous server acquisition and owner-held compatible game/client entitlements remain separate; no game packages, client data, mods, keys or saves were downloaded into or committed to the repository. Exact license and commercial/redistribution conditions need review before packaging; free server download is not permission to redistribute.

## Critical operational findings

- Native Linux arrived with Enhanced in May 2026. Server binaries and configuration must be pinned to selected branch and installed profile. Native Linux save filenames are case-sensitive; a different case or missing game_0.db can result in loading/creating an unintended world or triggering conversion. Never equate server launch with migration approval.
- Migration documentation describes copying/converting the old Exiled Lands database to the Enhanced filename if the target is absent. Maintain isolated copies and originals. Siptah is not a compatible whole-database merge into the integrated world; use only documented eligible character transfer, capture lost/nontransferable state (such as structures), and do not erase either source world. Character-transfer rules depend on version, official/private status and session type; do not infer universal transfer rights.
- Official region exclusions change enabled content/sublevels and can reduce resource usage; geography may still look present. Region exclusions, map selection, licensing and client compatibility are independent concepts.
- Settings metadata: 219 documented Enhanced entries, 6 marked restart-required, 27 BP-tagged, 72 dependency fields; 11 pattern entries. The source is non-exhaustive. Six restart-marked settings are AmbientLifeEnabled, BuildingReplicationDistance, DisableBuildingAbandonment, LandClaimRadiusMultiplier, NoOwnership and PVPEnabled. Preserve all rows, documentation metadata and edition changes in the supplementary catalogue rather than compressing settings into only grouped capabilities.
- Official network docs distinguish game and pinger UDP (default 7777 and game+1), query UDP 27015, optional RCON TCP 25575 and conditional Legacy EGS mod delivery TCP. Do not forward every port/protocol. Enhanced troubleshooting identifies stale build overrides and paired multihome args. Actual networking/registration and credentials need per-profile validation.
- RCON is not an interchangeable console or proof of operator authority. Community evidence enumerates 25 commands; several can mutate or delete world state, access database contents, or act on players. Separate read/write/mutation, verify target identity, actual effect, persistence and logs. Never use arbitrary privileged commands as harmless probes. Do not assume a save-now command or RCON confidentiality. Separate client encryption feature from administrative transport security.
- Mod approval is not just an enable/disable switch. Preserve ordered dependencies, versions, exact pak names, and UE4/UE5 compatibility. Enhanced ModHttp.ini grants outbound origins per mod using scheme, hostname and port, not paths. No automatic grants; explicit operator approval and separate network containment. Source and modified content license review is required independently.
- Publisher's December 10/11 update/backend incident affected character state. Official service restoration and private/co-op recovery are not interchangeable; the reported private recovery uses a pre-patch backup after the client update. A process restarting or accepting connections is insufficient recovery evidence. Define state-level acceptance, preserve known-good rollback artifacts and gate maintenance.
- Optional official Windows Dedicated Server Launcher v1.10.0 has separate scheduling, crash recovery, update countdowns, player detection via logs, backup/retention, notifications and optional HTTP control. Its historical backup filter must be verified against game_0.db specifically. Its old networking section and examples may lag the Enhanced docs. Avoid competing process managers and never equate absent roster logs with no players.
- Community pinned wrapper illustrates possible separate native volumes and a SQLite-consistent online backup implementation using SQLite backup API and retention. This is evidence of one approach, not official support, endorsement, code adoption or approved PSMS runtime. Confirm actual consistency, matching config/mod state, locks, integrity, restore and privacy independently.

## Capability group classification

**83 groups:** 18 C, 25 O, 40 E. C = common candidate, O = conditional/reusable candidate, E = Conan-specific evidence or constraint. These are independent discovery identifiers, not final shared requirements, deduplicated system features, architecture decisions or implementation promises. Detailed config and command rows are separate evidence, not additional capability-group counts.

## Common candidate capabilities (not yet generalized)

| ID | Capability group | Evidence-derived requirement candidate |
|---|---|---|
| CE-C01 | Distribution identity and version | Record app, server/client build, branch, depot, runtime, release timestamp and operator-chosen channel; no auto-switch to public. |
| CE-C02 | Authorized acquisition | Acquire official server through SteamCMD, separate from licensed client and Workshop packages; distinguish entitlement, authentication, download and installation. |
| CE-C03 | Resumable acquisition and integrity | Preserve partial acquisition where supported, retry safely, validate manifests and disk headroom; never treat validation as permission to replace state. |
| CE-C04 | Host and runtime compatibility | Distinguish PSMS operating system, game host operating system/architecture, native executable and compatibility runtime; avoid unsupported fallback. |
| CE-C05 | Installation/state separation | Independent binaries, configs, active saves, logs, mods, backups, caches and staging; preserve owned clients outside Git. |
| CE-C06 | Independent deployment identity | Multiple instances may coexist for other operators; isolate roots, credentials, ports, process ownership and world identities; owner's one-active-game goal remains. |
| CE-C07 | Config discovery and provenance | Discover valid release/config locations, generated files and documented keys; differentiate absent, blank, explicit default and unknown. |
| CE-C08 | Configuration change control | Stage before/after diff, validate syntax, preserve unknown keys and manual edits, detect generated rewrites, prevent concurrent write races. |
| CE-C09 | Credentials and private state | Protect access/admin/RCON passwords and Steam/notification secrets; redact logs, diagnostics and manifests; rotate scoped credentials. |
| CE-C10 | Start and readiness | Start selected deployment without approving updates, migration, cleanup or resets; independently verify process, listening services, world load and playable availability. |
| CE-C11 | Stop and shutdown evidence | Graceful stop with bounded waits, distinguish forced termination and verify process tree and world save; never claim generic save-now support. |
| CE-C12 | Update and rollback policy | Stage update, record build and compatibility, verify backup and recovery, notice maintenance, prevent unintended update path; support operator-selected rollback only with verified matching data. |
| CE-C13 | Backup creation and retention | Protect consistent private snapshots, metadata and integrity, retention count/age, reserve capacity, restore rehearsals, avoid pruning last known good copy. |
| CE-C14 | Restore and verification | Explicit source, destination, build/branch/mod set and permissions; isolate restore, verify world and player state before replacing original. |
| CE-C15 | Access control and network boundaries | Bind, firewall, restrict administrative endpoints, operator role separation; only game discovery exposure as needed. |
| CE-C16 | Log and diagnostic observation | Capture events without secrets/PII, rotation, health alerts, crash evidence, query/log/process discrepancies, correlate command/log effects. |
| CE-C17 | Resource and scheduling | Disk budget, RAM, CPU, storage/backup I/O and network; distinguish nominal requirements, real measurement and concurrent loads; maintenance windows. |
| CE-C18 | Audit and destructive actions | Record intent, target, approvals, reversible plan and outcomes; refuse ambiguous target; separately authorize deletes, wipes, admin and repair. |

## Conditional or reusable capability candidates

| ID | Capability group | Evidence-derived requirement candidate |
|---|---|---|
| CE-O01 | SteamCMD distribution and build identity | Dedicated app 443030 public and branch selection; track game client 440900 separately; Steam depot platform filtering and anonymous access evidence. |
| CE-O02 | Optional launcher interoperability | Official Dedicated Server Launcher is Windows tooling, not mandatory; do not infer it defines native Linux lifecycle. |
| CE-O03 | Steam Workshop dependency acquisition | Resolve item IDs, versions/content hashes, dependencies and platform support separately from game server; handle failure and update detection. |
| CE-O04 | Mod profile and ordered activation | Detect ordered modlist and managed/manual selection; avoid renaming pak files; preflight mod load/compatibility. |
| CE-O05 | Local mod packages | Allow authorized operator-owned local paks, segregate from Workshop cache and managed downloads; license/trust review. |
| CE-O06 | Extension version and serialization compatibility | Preflight assets, custom scripts, persistent identifiers and version compatibility; do not silently load unsupported mods or remove mod-owned state. |
| CE-O07 | Server browser and direct connectivity | Compare discovery/query registration, direct connect, in-game readiness and backend availability; private and unlisted are not identical. |
| CE-O08 | Bound interfaces and endpoint allocation | Per-instance interface/port validation, NAT/firewall and routing checks; separate public game vs private administration. |
| CE-O09 | Remote console protocol | Optional RCON, authenticated TCP; check availability, response framing, timeouts, rate limits, permissions, no assumption of transport encryption. |
| CE-O10 | Remote command capability discovery | Version-specific allowlisted commands and help, distinguish read/write/dangerous modes; no destructive probes. |
| CE-O11 | Live vs persisted configuration | Read effective values, staged config, restart-required keys and persistence after restart; never accept command acknowledgment as proof. |
| CE-O12 | Roster and identity resolution | Protect account/platform/character names and IDs; verify stable identity from current roster, no stale-index fallback. |
| CE-O13 | Player moderation | Kick/ban/unban with explicit verified target, reason and authority; record outcomes and reconcile lists. |
| CE-O14 | Whitelist and access restrictions | Enablement, list management, family-shared account behavior, regional/IP restrictions, login queue, AFK/ping conditional policies. |
| CE-O15 | Announcements and maintenance notices | In-game broadcast, countdowns, notifications; validate delivery where possible, avoid confidential macros. |
| CE-O16 | Population-aware maintenance | Use authenticated roster or validated logs; missing/stale logs means unknown, not empty; grace policy and operator override separately authorized. |
| CE-O17 | Crash observation and restart | Detect process ownership, backoff, minimum uptime, crash loops and repeated restarts; do not silently change build or save. |
| CE-O18 | Administrative HTTP control | Optional launcher web status/start/stop/restart; protect password and network; TLS/authorization/endpoint contract not established. |
| CE-O19 | Diagnostics and profiling | CPU/tick, heap/memory, network capture, log reports, runtime overhead and cleanup; restricted time-bound controls. |
| CE-O20 | Database snapshot consistency | SQLite online backup API or stopped consistent copy candidate; account for journal/WAL state, verify integrity and backup artifact contents. |
| CE-O21 | Backend dependency status | External account/login/discovery service outages can impact otherwise healthy servers; differentiate unavailable vs data loss. |
| CE-O22 | Time windows and localization | PvP/scheduled world event windows, server clock/timezone and weekday/pattern conversion; verify daylight-saving and wrap semantics. |
| CE-O23 | Operator-authorized game admin | In-game admin credentials/UI and console distinct from remote and host authority; no automatic grant of gameplay privileges. |
| CE-O24 | Migration dry run and isolated rehearsal | Clone private state, verify source and target builds/configs and ownership, check recoverability, record transformation and data loss before switch. |
| CE-O25 | State diagnostics with read/repair separation | Report invalid/unknown schema, avoid arbitrary repair or live SQL; mutation requires narrowly scoped authorization and recovery plan. |

## Conan-specific capability candidates and edition constraints

| ID | Capability group | Evidence-derived requirement candidate |
|---|---|---|
| CE-E01 | Legacy versus Enhanced branch/profile | UE4 Legacy branch and UE5 public edition; separate build identity, settings, mods, save naming, runtime, client match; do not collapse into one config. |
| CE-E02 | Native Linux Enhanced server | Official UE5 Linux server support; use executable and exact-case path evidence; actual runtime dependencies, permissions and native readiness to validate. |
| CE-E03 | Legacy Windows and compatibility | UE4 Windows official distribution; Linux Wine-style runtime is compatibility candidate rather than official native UE4; independently verify. |
| CE-E04 | Client storefront and console boundaries | Enhanced launched on Steam; publisher distinguishes EGS/Windows Store Legacy and console UE4; no assumed self-host console connectivity or cross-edition crossplay. |
| CE-E05 | Legacy Exiled Lands and Siptah map selection | Separate legacy map/world databases and map selection; preserve campaign identity and never substitute one save for the other. |
| CE-E06 | Enhanced combined world and region exclusions | UE5 combined map; optional excluded regions affect active sublevels/functions and memory; may remain visible; not a legacy map switch. |
| CE-E07 | UE4 forward conversion and rollback boundary | Protect original UE4 world and use isolated target copy; Enhanced conversion is not reversible into Legacy by copying the converted database. |
| CE-E08 | Enhanced active world database identity | game_0.db active dedicated save; first start can copy/convert game.db when absent; do not overwrite existing UE5 world or authorize migration simply by launching. |
| CE-E09 | Linux filename case | Preserve exact lowercase save naming; detect case collisions when moving from case-insensitive filesystem and stop before a fresh or wrong world is created. |
| CE-E10 | Legacy Siptah transfer loss | Separate legacy Siptah DB cannot merge as a whole into combined world; approved character-transfer route can retain selected character state/items/followers, not buildings; preserve original. |
| CE-E11 | Character transfer authority | Edition-specific private/official, PvP/PvE, source/destination eligibility, cooldown and whitelist constraints; no assumption that any server can import/export or bypass backend policy. |
| CE-E12 | Regional and server-transfer settings | RegionAllow patterns, RegionBlockList, ServerTransferEnabled, ServerTransferServersWhitelist, CanImportDirectlyFromSameServer, merge controls; verify scope and prerequisites, not an automatic transfer feature. |
| CE-E13 | Mod UE4 to UE5 conversion | Enhanced mods require compatible UE5 build/recook; mod content and persistence may be incompatible; do not silently force upgrade or remove legacy profiles. |
| CE-E14 | Mod stable identity transition | Publisher's staged mod identifier/persistence migration requires exact compatibility evidence; protect Mod-owned row and asset identities across upgrades. |
| CE-E15 | Per-mod outbound HTTP authorization | Individual ModHttp.ini origin policy, explicit approval, scheme/host/port distinction, quote, no path-based allowlist claim, restart, request logging; separate network isolation. |
| CE-E16 | Conan endpoint relationships | Game UDP default 7777, pinger UDP game+1, query UDP default 27015; legacy EGS-only mod-download TCP condition; RCON TCP 25575 separate; detect derived collisions. |
| CE-E17 | Conan version and multihome pitfalls | Stale Engine.ini build overrides may reject matching clients; paired -MULTIHOME and -MULTIHOMEHTTP for registration; preserve unrelated settings. |
| CE-E18 | Config section and launch precedence | Engine.ini OnlineSubsystem/OnlineSubsystemNull and URL, ServerSettings.ini ServerSettings, Game.ini RconPlugin/GameSession; wrong equivalent-looking section may do nothing. |
| CE-E19 | Conan credentials and client encryption | Separate join password, in-game admin password and RCON secret; Enhanced client connection encryption uses join password as documented, not proof of RCON security. |
| CE-E20 | Documented Enhanced setting metadata | 219 heading entries; preserve 6 restart-required keys, conditional values, patterns, blanks/absences and Blueprint designation; generated/runtime schema unverified. |
| CE-E21 | Game progression and experience | Experience, recipes/blacklists, crafting cost/rates, fuel, inventory decay, resource yields and respawn; validate numeric semantics and difficulty impact. |
| CE-E22 | Crafting and building from storage | UE5 new radius controls, personal vs shared storage, ownership and building interactions; version-specific units/ranges and setting effectiveness. |
| CE-E23 | Survival simulation | Hunger/thirst active/idle/offline, stamina and exhaustion, corruption, durability, corpse/death behavior and offline characters; preserve dependencies. |
| CE-E24 | Combat and NPC simulation | Player/NPC damage and spawn/respawn, friendly fire, target lock, combat modes, fatalities, mount endurance and NPC corpses; policy not default selection. |
| CE-E25 | PvP and PvE rules | PvP enabled requires restart per reference; separate building damage, timed windows, dynamic building damage, whitelist, avatar/time restrictions and dependencies. |
| CE-E26 | Building ownership and land claims | NoOwnership and LandClaimRadiusMultiplier restart requirements, building placement, pickup, ownership, landclaim, exclusions and validation; don't flatten scope. |
| CE-E27 | Building decay and abandonment | DisableBuildingAbandonment restart-required, decay score/times, cleanup and automatic demolition; protect against unintended expiry and destructive changes. |
| CE-E28 | Building replication and performance | BuildingReplicationDistance restart-required, preloading, validation and related UE5 caching changes; distinguish server/load/client experience. |
| CE-E29 | Follower and thrall management | Thrall conversion, damage, decay, rescue, unconsciousness, scouting, cooldowns, feed range, follower limitations; check effective values. |
| CE-E30 | Follower overflow cleanup loss | Minion population base/per-player, overage and cleanup options may remove followers; requires explicit operator decision after impact assessment. |
| CE-E31 | World events and environmental rules | Day/night/dawn scales, sandstorm/storm, elder things/surge/avatar and event gating; distinguish legacy/region/global relevance and prerequisites. |
| CE-E32 | Chat, clan, privacy and community rules | Clan size, global/local chat, voice, formatting, flood controls, player visibility, event log cause privacy, nudity control and server messages. |
| CE-E33 | Conan RCON command scope | 25 community-reported command names, version-specific verify; separate player/session/admin/world/diagnostic privileges, no known generic save-now command. |
| CE-E34 | Conan player-target ambiguity | con uses exact account token rather than name, userid, numeric platform ID or transient index; quote safely, reject ambiguous/unsafe input, do not infer from character name. |
| CE-E35 | Conan building diagnostics and mutations | buildingquery supports query and destructive modes; buildingdestroy, contribution, owner lookup, validateallbuildings; gate mutation separately and verify side effects. |
| CE-E36 | Conan arbitrary command and SQL boundary | exec may acknowledge but output in logs; con executes player context; sql can touch live world data; no exposed arbitrary command/SQL as generic routine workflow. |
| CE-E37 | Official launcher backup/version caveat | Launcher historical filename filter and new game_0.db semantics; explicitly verify actual backup captures active DB plus configs/logs/mod metadata for selected release. |
| CE-E38 | Official launcher scheduling semantics | Automatic update/check, restart timing/countdown, crash detection, start at login, log-derived population and notification/web controls are independently conditional; don't duplicate competing authorities. |
| CE-E39 | Funcom backend update incident and recovery | December 2026 character state loss associated with backend/patch; documented recovery advises matching updated client then restore pre-patch private backup, not mere process restart. Verify identity/state before re-opening. |
| CE-E40 | Conan-specific controlled wipe and world replacement | Do not delete, rename or replace active database as installation/update recovery by default; explicit new-world request and tested backup required. |

## Source register and precedence

Primary publisher/developer sources (current Enhanced documentation takes precedence over stale Legacy examples within its scope):

- [Funcom dedicated-server setup and ports](https://www.conanexiles.com/dedicated-servers/) — config locations/ports, admin credentials, official hosting.
- [Enhanced server settings](https://exiles-enhanced.inflexion.io/servers/settings/) — setting headings, metadata and caveats; non-exhaustive.
- [Enhanced native Linux](https://exiles-enhanced.inflexion.io/servers/linux/) — host profile and case sensitivity.
- [Enhanced UE4→UE5 migration](https://exiles-enhanced.inflexion.io/servers/ue4-ue5-migration/) — active database and conversion.
- [Enhanced regions](https://exiles-enhanced.inflexion.io/servers/regions/) — exclusion behavior and optional regions.
- [Enhanced troubleshooting](https://exiles-enhanced.inflexion.io/servers/troubleshooting/) — version overrides, mods and multihome.
- [Enhanced Mod HTTP](https://exiles-enhanced.inflexion.io/servers/mod-http/) — origin-level per-mod decision and logging.
- [Conan Exiles official news and patch notes](https://www.conanexiles.com/blog/) — Enhanced May 5 release notes/FAQ, character migration, update/incident notes and stable identity changes (specific observed dates documented above; latest behavior must be rechecked per installed release).
- [Official Dedicated Server Launcher forum, 1.10.0](https://forums.funcom.com/t/conan-exiles-dedicated-server-launcher-official-version-1-10-0-beta/21699) — optional Windows launcher and operational controls; evolving thread, distinguish dated posts.
- [Historical official technical manual](https://cdn.funcom.com/downloads/ConanExiles_TechManual.pdf) — legacy setup/acquisition; resource estimates and options are historical, not an Enhanced schema.

Secondary evidence:

- [SteamDB dedicated-server app](https://steamdb.info/app/443030/), [depots/branches](https://steamdb.info/app/443030/depots/), [launch config](https://steamdb.info/app/443030/config/), [client](https://steamdb.info/app/440900/depots/) — distribution metadata mirror, not direct install or binary inspection.
- [Community RCON command reference](https://github.com/PlaTlol/PlaTs-Gaming-CE-Enhanced-RCON-Admin/blob/main/RCON_Commands.md) — author-reported test June 2, 2026; behavior and identity hazards supplemental, not definitive official API. Exact fields and narrow command scopes require real validation.
- Pinned [community wrapper](https://github.com/balnaimi/conan-exiles-server/tree/4cf865f6020e9fbf9948f2bdfdaee615b367fd97) — examined [runtime notes](https://github.com/balnaimi/conan-exiles-server/blob/4cf865f6020e9fbf9948f2bdfdaee615b367fd97/research/runtime-configs/2026-06-19-enhanced-ue5-notes.md), [native entrypoint](https://github.com/balnaimi/conan-exiles-server/blob/4cf865f6020e9fbf9948f2bdfdaee615b367fd97/scripts/native/entrypoint.sh), [native backup](https://github.com/balnaimi/conan-exiles-server/blob/4cf865f6020e9fbf9948f2bdfdaee615b367fd97/scripts/native/backup.py), [native compose](https://github.com/balnaimi/conan-exiles-server/blob/4cf865f6020e9fbf9948f2bdfdaee615b367fd97/docker-compose.native.yml), and [environment example](https://github.com/balnaimi/conan-exiles-server/blob/4cf865f6020e9fbf9948f2bdfdaee615b367fd97/.env.example). Independent wrapper, no adoption selected. Example secret defaults must not be used.
- Historical community/fandom wiki evidence is secondary and potentially stale; direct full legacy wiki retrieval returned 403. No complete executable-generated UE4 schema is claimed.

## Acceptance gaps / future verification matrix

| Area | Before claiming a supported operational capability |
|---|---|
| Acquisition/identity | Fetch each chosen branch through authorized SteamCMD, pin build/depot, verify exact files/executables, record OS/arch dependencies and launch flags; no binary acquired in this pass. |
| OS profiles | Native UE5 Windows/Linux first-run generation, ownership/case, signals/shutdown, ports, user rights, path separators, correct world load; Legacy Windows and any compatibility host independently. |
| Configuration | Record generated files plus official catalogue, typed constraints/defaults, unknown key preservation, effective override ordering and restart effects; verify Legacy schema rather than reusing the Enhanced table. |
| Networking/auth | Client connect/query/browser, derived ports, multihome, private servers, platform and build compatibility, join/admin/RCON separation and access controls; test no password exposure and administrative isolation. |
| Saves | Test each named database, isolated conversion and case collisions, consistent snapshot under load versus stopped state, restore, persistent character/building/follower/economy state and original rollback, including incident scenarios. |
| Character transfer | Verify permitted source/destination profiles and current transfer restrictions, data retained/lost, account handling and abort/recovery; no cross-map whole DB merge promise. |
| Mods/regions | Test edition-specific ordered packages, dependency mismatch, mod removal/persistent IDs, exclusion/reinstatement effect and resource impact, origin allow/deny/restart and logging; do not expose unrestricted outbound permissions. |
| Admin/control | Capture per-build read-only help, check RCON protocol and identity rules, safe setting read/write/persist in disposable private world, validated role/authority boundaries, bounded diagnostics; destructive commands require explicit isolated tests and approval. |
| Launcher and operations | Verify actual launcher version/backup contents (including game_0.db), missing log behavior, scheduler conflicts, crash recovery, authenticated private web control, redaction; evaluate without assuming PSMS must use the launcher. |
| Resources and rights | Measure current build cold/warm and loaded, concurrent limits, staged updates and backup budget; review current vendor terms and dependencies before packaging; keep proprietary client/server/mod content outside Git. |

All practical documentary coverage above is preserved with explicit unresolved live/Legacy-schema gaps. This completes the current independent requirements pass, not the later comparative/design gate and not an assertion that every undocumented internal engine option has been enumerated. No server or client download, migration, launch, destructive test, actual game administrative action, or architecture selection performed. The next selected family in the existing sequence is 7 Days to Die.
