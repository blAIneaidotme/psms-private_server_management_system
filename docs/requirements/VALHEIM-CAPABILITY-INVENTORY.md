# Valheim — capability inventory

**Date:** 2026-12-17
**Status:** independent documentary discovery complete for this selected game family; integration, deployment, live verification, implementation and cross-game design not approved.
**Scope:** publisher's Valheim dedicated server; pre-1.0 and 1.0 release profiles, Steam and PlayFab, stock vs optional extensions. One game family and edition. See [configuration and administrative catalogue](VALHEIM-CONFIGURATION-CATALOGUE.md) for detailed option evidence. No client, game/server binary, mod package, player save or credentials acquired or committed.

## Evidence and release profile

- [Official dedicated-server guide](https://www.valheimgame.com/support/a-guide-to-dedicated-servers/) (2024; shipped manual is release-specific future check). Official launch, access, backup, backend, and world modifier controls. [1.0 release](https://www.valheimgame.com/news/valheim-1-0-has-arrived-/), [1.0 FAQ](https://www.valheimgame.com/support/valheim-1-0-faq/), [1.0.32 hotfix](https://www.valheimgame.com/pt/news/hotfix-1-0-32/) (30 Nov 2026; 1.0.30+ network compatibility). Publisher 1–10 players.
- [SteamDB dedicated app 896660](https://steamdb.info/app/896660/depots/), third-party Steam metadata snapshot, not official download guarantee. Public build 27032955 (Nov 30), default_old 26266951 (Oct 28), pre1_0 21981590 (Feb 20), preal 20221240, prebw 20221628, precta 20221863, preml 20222098. Verify availability and exact game/version mapping before choosing branch. Separate client app 892970.
- Windows depot 896662 ~1.90 GiB installed / 1.74 GiB download; Linux 896661 ~1.93 / 1.75 GiB; macOS 896663 ~1.94 / 1.73 GiB. Redist evidence Windows ~64.72 MiB installed/23.13 MiB download; Linux ~106.13/35.03 MiB. Additional caches, filesystem, updates, dependencies and world growth not included. Metadata indicates native macOS package (desktop Intel/Apple Silicon metadata); actual host compatibility unverified. PSMS owner requires Linux and Windows, not macOS support by inference. Steam client FAQ estimates roughly 4.3 GiB download on most platforms, Xbox One 3.0, Mac App Store and MS Store 6.5; client and server acquisition distinct. No authoritative current dedicated CPU/RAM minimum identified; do not substitute graphics/client requirements for headless hosting.
- Historical Linux guide: libatomic1, libpulse-dev, libpulse0 and minimum library symbols; official Docker launch/volume alternative. Native scripts include Windows start_headless_server.bat, Linux start_server.sh (SteamDB also lists start_server_xterm.sh), macOS start_server.command metadata. Do not edit update-overwritten scripts. 
- [1.0.15 incident notice](https://www.valheimgame.com/news/patch-1-0-15/), [1.0.17](https://www.valheimgame.com/news/patch-1-0-17/), [1.0.30](https://www.valheimgame.com/news/patch-1-0-30/) distinguish data-loss bug in conversion, chunk splits and backup timing. [1.0.20](https://www.valheimgame.com/news/patch-1-0-20/) documents CPU/achievement-related fixes; platform patch delivery can differ. Do not assume crossplay or exact display number implies reproducible network/build compatibility.
- [Version-specific modifier tests](https://www.keepworlds.com/blog/valheim-world-modifiers), [publisher mod stance](https://www.valheimgame.com/news/valheim-and-mods/), [EULA](https://www.valheimgame.com/eula/). Official mod support absent; no assumption of Workshop or console mods. Optional repositories pinned and inspected in the companion catalogue, including [world format reference](https://github.com/community-valheim-tools/fejdit/blob/b2bc4b381da26d3d97cce0eb05ab3c93ad17513f/docs/world-formats.md).
- Sources have distinct strength: publisher docs/release notes are primary; SteamDB is mirrored metadata; exact mod/format references are pinned upstream third-party documentation; secondary host testing is evidence for its tested versions only. No decompilation, game install, source execution, test account login, player or live infrastructure changes.

## Candidate classification

**76 grouped documentary candidates** (18 common, 25 optional/conditional, 33 game-specific). Classifications tentative until all 20 families compared. Each row is an independent comparison requirement; not an approved API, data model, deployment, policy or feature guarantee. A group may contain multiple individually enumerated options.

### Common candidate groups

| ID | Group | Requirement / evidence |
|---|---|---|
| VH-C01 | Distribution provenance | Acquire the official DS independently of client; verify exact Steam app, branch, build, platform depot and manifest, preserve artifact metadata; no redistributed binaries. |
| VH-C02 | Acquisition and storage | Download/resume/retry/update/verify as separate operations with bandwidth, free space and temporary storage checks; distinguish acquisition cache, install files, owner client, world data and backups. |
| VH-C03 | Install verification | Verify executable, libraries, manual, version, ownership and integrity before start; success of package command alone not enough. |
| VH-C04 | Deployment identity | Separate instance name, world selection, host identity, service account, release and ownership; avoid duplicate mutable paths. |
| VH-C05 | Host profile | Independently discover operator OS and hosting OS, CPU architecture, runtime prerequisites and dependencies; no implied unsupported host support. |
| VH-C06 | Configuration provenance | Track source/desired/effective/persisted values, version and defaults; unsupported/unknown distinct from false or absent. |
| VH-C07 | Secret protection | Passwords and remote admin credentials must be protected from process listing, service logs, backup and Git; source examples not defaults. |
| VH-C08 | Endpoint allocation | Inspect local binding, protocol, interface, firewall/router, advertised address and external dependencies; detect collisions per host. |
| VH-C09 | Lifecycle separation | Install, start, process running, listening, backend registration, loaded world, authentication and actual client join distinct outcomes. |
| VH-C10 | Graceful shutdown | Drain or notify players, request supported save/stop, wait exit and save completion, capture timeout/offline recovery; destructive termination last resort. |
| VH-C11 | Runtime supervision | Handle crash and repeated failure separately from intentional stop; backoff and capture evidence, do not auto-migrate or update on retry. |
| VH-C12 | Observability | Logs, resource usage, connection status and version; bound storage, redact IDs/secrets and avoid claiming perfect roster/playability. |
| VH-C13 | Persistent state inventory | Locate all server-owned persistent files and player-owned state; separate binary and cache, mutable data, configuration, permissions and metadata. |
| VH-C14 | Backup policy | Capture consistent snapshot, retention, destination, free-space impact, checksums, access scope and completeness; operator approval for deletion. |
| VH-C15 | Restore workflow | Offline or reliably quiesced restore to isolated destination; validate world identity and dependencies, verify start/join and safe rollback; never overwrite sole copy. |
| VH-C16 | Update governance | Separate staged maintenance, compatibility check, explicit authorizations, state snapshot and change/readback; binary downgrade not state downgrade. |
| VH-C17 | Extension governance | Explicit mods and optional tools, source/license/hash/version, trust boundaries, matching clients and dependency graph; isolate from stock profile. |
| VH-C18 | Scale and deployment planning | Measure idle, loaded, concurrent, save and update resource peaks later; single active owner scenario vs aggregate other operators; no hardware assignment. |

### Optional or conditional candidate groups

| ID | Group | Requirement / evidence |
|---|---|---|
| VH-O01 | SteamCMD profile | Dedicated server app 896660 vs client 892970; anonymous install documented by secondary tools; verify login/branch entitlement and exact installed manifest. |
| VH-O02 | Steam branch management | Stable, old stable, public-test and historic branches independently identified; no silent beta switching or assumed equivalent versions; saved-state compatibility independently tested. |
| VH-O03 | Executable launch paths | Windows bat, Linux shell/xterm, macOS command metadata; preserve operator-owned copy/options outside overwritten stock scripts. |
| VH-O04 | Linux runtime prerequisites | Historical libatomic1, libpulse-dev/libpulse0, GLIBC_2.29 and GLIBCXX_3.4.26 evidence from official guide; test actual build and host architecture; dependency install requires consent. |
| VH-O05 | Official Docker path | Publisher ships docker_start_server.sh and configurable named data volume (historical guide); verify current script/image/architecture and volume ownership; no selected container design. |
| VH-O06 | Community container profile | Pinned wrapper, /config and /opt/valheim volumes, writable install/depot cache, UID/GID, stop timeout, network and schedule; avoid root and excessive capabilities by unreviewed default. |
| VH-O07 | Wrapper backup scheduler | Cron, idle conditions, count/age, compression, destination, pre/post hooks; separately test consistent snapshot under 1.0 and retention before relying on it. |
| VH-O08 | Wrapper update scheduling | Idle-aware update and restart, clock/timezone, UDP idle heuristics; false idle risk, explicit upgrade permission despite auto-update support. |
| VH-O09 | Wrapper status/supervisor | Optional HTTP status and control available only with wrapper; public server status limitation, authentication/network boundaries and credentials; not stock REST. |
| VH-O10 | Wrapper hooks and log sinks | Pre/post events, regex hooks, remote syslog; treat arbitrary shell as privileged, prevent command injection/data exfiltration and secret logging. |
| VH-O11 | Query backend observations | Community Steam A2S query lead, public status and relay join-code reporting; distinguish backend-specific capability and probe after actual install. |
| VH-O12 | In-game remote administration | F5 client console and authorized user session; vanilla moderator commands not equivalent to PSMS remote host terminal. |
| VH-O13 | Administrative read/write semantics | Classify roster/list/state/info, kick/ban, world save, gameplay mutation; confirm command effects and readback per version. |
| VH-O14 | RCON plugin | Pinned ValheimRcon BepInEx extension, independent port base+2, password/IP filters and optional Discord; validate authentication, protocol and transport; not stock. |
| VH-O15 | RCON extension rights | 53 command headings, including object operations, raw console and extension commands; separate read/mutations, irreversible effects, privilege and result-size limits. |
| VH-O16 | Server Devcommands | Admin client and optional server mod, 63 documented explicit config keys, alias and multi-command execution, gameplay/admin changes, privacy and audit; no stock assumption. |
| VH-O17 | Mod loader profiles | BepInEx/patchers/plugins/config, exact versions, Jotunn/ServerSync where mods require them; verify compatibility with Unity version and native host. |
| VH-O18 | Mod source and manifest | Thunderstore and pinned upstream repos, plugin hashes, versions/dependencies, client/server requirements, accepted trust/license; no Workshop assumed. |
| VH-O19 | Mod configuration synchronization | Server-enforced vs local config, client/server compatibility, optional mod handshake and mismatches; versioned state separately. |
| VH-O20 | Mod-only character ownership | Valheim Enforcer changes vanilla trust boundary; both sides require plugin; migration and first-join behavior can alter inventory/progression. |
| VH-O21 | Extension character recovery | Optional archive coordination across world and character saves, crash snapshot verification and duplication risk; player-authorized restore, no implied vanilla support. |
| VH-O22 | Extension auditing and privacy | Enforcer reports item/skill changes, mod enforcement, potential client scans, logs and integrity checks; explicit consent and privacy review; no automatic anti-cheat/punishment selection. |
| VH-O23 | Third-party offline inspection | fejdit metadata readback, copy-only analysis, supported format version; Rust 1.88+ build; no reliance until tested. |
| VH-O24 | Offline repair/migration tools | Pinned tool supports version-aware repair and rename/upgrade; dry-run/read final output, prerequisite backup and explicit approval; never automate destructive repair. |
| VH-O25 | Platform distribution/legal policy | Authorized client purchases/downloads and game server acquisition; publisher mod stance, EULA and licenses require later legal review; no redistribution, commercial rights or console modification implied. |

### Valheim-specific candidate groups

| ID | Group | Requirement / evidence |
|---|---|---|
| VH-E01 | Stable 1.0 release | Publisher 1.0.32 (2026-11-30); network compatibility stated for builds from 1.0.30, do not reject solely by unequal display patch number. |
| VH-E02 | Legacy and current world formats | Pre-1.0 world version <=39 matched .fwl/.db; version 40+ 1.0 chunked world directory. Preserve both profiles within one family and edition. |
| VH-E03 | Chunked save generation | _main.N.fwl2 metadata, _main.N.db2 simulation state, _main.N.chunks index, _main.N.ok completion marker, referenced .chunk revisions. Whole coherent folder; latest complete generation plus dependencies not isolated latest files. |
| VH-E04 | Incremental saves | Changed chunks receive new versions; index can reference older chunk revisions. Never delete/recombine chunks based on mtime or newest filenames; validate completeness against index. |
| VH-E05 | World folder and metadata identity | worlds_local/<world>, filename/metadata, associated world identity, seed and join records; check exact selected existing world, prevent unintentional create. |
| VH-E06 | Legacy backup pairs | Preserve matching .db/.fwl and appropriate .old/backups as pair; no arbitrary mixing or treating .db as SQL. |
| VH-E07 | Chunked rotating backups | Track world backup directory variants including timestamped auto backups; game-generated cadence and backup count distinct from external archive and character saves. |
| VH-E08 | Forward conversion governance | Legacy open in 1.0 may convert at save; preserve pre-conversion snapshot and exact runtime, stage separately; conversion is distinct authorization. |
| VH-E09 | Conversion data-loss incident | Publisher 1.0.15 notes 1.0–1.0.11 conversion lost stand item levels/variants; patch 1.0.12 fixed new conversions, not retroactive repair; assess intervening progress and recovery evidence. |
| VH-E10 | Chunk split and save bug regression | 1.0.17 fixed chunk splitting causing world object loss; 1.0.30 fixed mistimed world/character backups and updated Unity for security; verify release impact and restore. |
| VH-E11 | Character state boundary | Vanilla .fch belongs to player local/cloud; inventory, skills, map/progression may travel across worlds. Host world restore cannot undo client-owned loss. |
| VH-E12 | Cloud save boundaries | 1.0 chunk count impacts cloud storage; select local-world management via approved game UI and transfer complete directory; Xbox/MS Store PC sync supported, other cross-platform sync not promised. |
| VH-E13 | Imported worlds | Transfer user-owned exact local save path, complete files and case; no save in two running deployments. Cloud import and export are explicit operations. |
| VH-E14 | World generation/seed | No official dedicated seed CLI established. Generate on authorized client and transfer or explicitly create; preserve existing seed/world identity and explored geography. |
| VH-E15 | World content transitions | New biomes/locations and unexplored areas may differ on old worlds; publisher recommends fresh worlds where applicable, never auto-wipe. |
| VH-E16 | Steam backend | Steam-only clients; base and base+1 UDP, normal direct IP/browser/LAN behavior; port forwarding for outside NAT when required. |
| VH-E17 | PlayFab crossplay | Flag chooses relay, no inbound router forwarding required per publisher; external relay dependency; join code/public IP/browser, not local or loopback IP. |
| VH-E18 | Crossplay instance identity | -instanceid distinct when port and MAC coincide; independently validate game socket allocations and relay registration, code exposure/rotation. |
| VH-E19 | 1.0 client platform matrix | Steam Windows/Linux/macOS, MS Store Windows, Mac App Store, Xbox One/Series, PlayStation 5, Nintendo Switch 2. No PS3 profile. Console join does not imply native console dedicated hosting. |
| VH-E20 | Capacity bound | Publisher 1–10 players; no stock max-player override established. Modded cap separate performance/compatibility research. |
| VH-E21 | Public visibility | -public toggles server discovery, not authorization. Hidden Steam server may support LAN join; not equivalent to relay-private policy. |
| VH-E22 | Platform identity access files | adminlist.txt, bannedlist.txt, permittedlist.txt rooted in savedir; case-sensitive Platform_UserID from F2/log. Distinguish platform from display name. |
| VH-E23 | Permitted-list semantics | An entry turns list into allowlist; do not rewrite all IDs or confuse denied connection and explicit ban; verify precedence, live reload and admin retention. |
| VH-E24 | Native moderation | Documented kick/ban/unban/banned F5; verify exact targeting, case and identity; stock no documented broad devcommand interface or REST/RCON. |
| VH-E25 | World rule presets | 7 official presets; preset overwrites preceding modifiers. World modifier state exists inside world, not only command line. |
| VH-E26 | Five slider families | 22 documented non-default choices: combat, death penalty, resources, raids, portals; numeric mappings version-specific and community tested; confirm actual effects. |
| VH-E27 | World rule checkbox keys | 4 official named keys, additional 1.0 fire evidence; distinguish raw key/value form from validated menu controls. |
| VH-E28 | Additive key state | Omitting modifier/checkbox on restart does not necessarily clear it, invalid raw keys may persist. Preserve current state or authorized replace/reset; read effective and persisted result. |
| VH-E29 | World rule ordering and units | Preset then modifier and raw keys; one argument for compound key/value; eventrate inverse frequency; stale combat key risk. Never rely on successful process start as configuration validation. |
| VH-E30 | Player death effect | Hard/hardcore settings can delete inventory/reset skills on client outside host backup. Inform players, confirm scoped authority; rollback not assumed. |
| VH-E31 | Achievement compatibility | Eligibility depends on game build/settings and cheat status; official and secondary evidence not identical for exact presets. Verify/communicate consequence; no bypass operation. |
| VH-E32 | Vanilla backup timers | Defaults save 1800 s; 4 backups, short 7200, long 43200; distinct retention intervals. Verify handling offline/idle and save completion, capacity. |
| VH-E33 | Graceful world readiness | Publisher launch log reports backend connection; verify world load, world identity, actual backend/client compatibility and graceful Ctrl+C save/exit, not merely running process. |

## Critical operational acceptance matrix (future testing, not executed)

| Scenario | Required independent proof |
|---|---|
| Fresh native Windows and Linux deploy, optional macOS metadata | Build/install manual and binary, runtime dependencies, operating service user, writable selected paths, local launch, resource measurement and successful legitimate client join. Do not certify macOS until explicitly selected/tested. |
| Steam vs PlayFab | Appropriate port ranges, discovery, NAT/relay dependency, visibility and authorization with permitted/denied users; Steam-only restrictions, crossplay platform/patch matrix and disconnect behavior. |
| Existing vs new world | Explicit selection, correct case/identity/seed, old/new layout recognition, unexpected missing path fails before creation, no accidental conversion. |
| Legacy conversion | Independent copy, preserved old package and source save; compare objects, levels/variants, containers, progression and new chunks; verify loaded world and save/restart; failure returns to unchanged original. |
| Chunked crash/recovery | Interrupted save with stale/absent marker and missing referenced chunk; ensure no acceptance of partial generation; backup under concurrent saves only if consistency demonstrated; verify restore in isolation. |
| Backup and rollback | Inventory root, world files, permissions, config, mod state, separate player-owned state; archive integrity and retention, verified restore/join, correct characters, report what cannot be restored. |
| World modifiers | Existing imported setting persists without flags; preset reset, slider order, stale keys, compound quoting, typo/no-op, valid ranges, effects before/after save, explicit destructive changes and achievement consequences. |
| Accounts and moderation | Case-sensitive platform IDs, empty/nonempty allowlist, admin and ban precedence, reloading files and client moderation, revoke/grant and readback; avoid lockout. |
| Lifecycle | Ctrl+C or validated equivalent, timed exit/save, process crash and repeat failures, no automatic mutation on restart; verify world health independently from registration status. |
| Updates | Observe branch/build, user authorization, snapshot, client/console patch lag, engine/mod compatibility, isolated migration and rollback, no accidental auto-update by wrapper. |
| Modded profiles | Verified package pins and source licensing, dependencies and client-side requirements, RCON credentials/filters/destructive capabilities, authoritative character opt-in/migration/archive recovery, privacy review; disabled or unavailable on untested profiles. |
| Resource/capacity | Actual 1–10-player and modded-world workload CPU/RAM/IO, disk peak and save duration, growing chunk count, bandwidth/relay effects, multiple instances and distinct endpoints on real host. |

## Discovery gaps and exclusions

Current actual shipped 1.0.32 manual, command-parser ranges, SteamCMD installation, anonymous/historical branch eligibility, OS package/architecture/dependency support, graceful Windows service/Linux signal handling, native query/roster and ACL reload semantics not executed. Exact 1.0.32 supported modifier/readback and crossplay builds, automatic backup details and world migration/validation, mod loader and plugin compatibility, network and performance tests pending. Native RCON, REST, stdin command API, native server-authoritative characters, native console-hosted dedicated server, PS3 compatibility, stock server-side player inventory restore, proprietary asset redistribution and unrestricted client mod support **not established**. No claim that external service is offline-capable or self-hosted. Preserve these gaps for comparison and later prototype acceptance, not silently convert them to supported settings.

Do not use this pass to select the common PSMS architecture. Continue independent discovery in registered order.
