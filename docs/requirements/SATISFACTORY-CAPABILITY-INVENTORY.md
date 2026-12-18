# Satisfactory — independent dedicated-server capability inventory

**Discovery date:** 2026-12-18  
**Status:** Grouped documentary discovery recorded. No installation, server/client connection, API exercise, license determination, architecture selection, mod installation or runtime certification.  
**Scope:** Native PC dedicated server (Windows/Linux); historical game versions and optional wrapper/mod profiles are within this game family, not new selected editions.  
**Companion:** [versioned configuration and operational catalogue](SATISFACTORY-CONFIGURATION-CATALOGUE.md).

## Independent findings

### Acquisition and compatibility

Coffee Stain provides a native x64 dedicated-server tool for Linux and Windows. It is distributed through Steam, anonymous SteamCMD (app 1690800), and the Epic channel; client and dedicated-server packages are separate. As of the research date the latest publisher patch observed is 1.2.5.3 (December 15, 2026), mirror-recorded changelist 588266. SteamDB observes dedicated tool public and experimental branches both at build ID 27395949, corresponding to that day's depot update; Steam build ID is not the network changelist. Current source package, runtime prerequisites, exact client/server builds and live compatibility are not independently verified. Native console-to-PC peer-hosted crossplay introduced in 1.2.5.0 does **not** enable console clients on dedicated servers; publisher FAQ also excludes cross-platform save progression. PC Steam/Epic clients are distinct from those console multiplayer cases.

### Port and state boundaries

1.0 simplified historical ports into primary TCP/UDP (7777 default); 1.1 introduces a separate reliable TCP channel, default 8888. Configured primary port may advance if occupied; an explicitly requested reliable port fails if busy, while automatic allocation scans a configured range. The publisher documents external-port advertisement/remap via reliable-port override/range, not arbitrary translation of the primary port. A successful HTTPS or UDP poll does not guarantee that reliable gameplay traffic is reachable. Use observed bound/advertised endpoints and actual join tests rather than a static port list. Preserve separate deployment identity for multiple instances.

The lightweight little-endian UDP state query differentiates idle (no world), loading and playing and can stay available during save/map loading when HTTPS temporarily cannot handle requests. State revisions distinguish game state, options, creative settings and save collection. No-response is not a positive offline event; validate retry/backoff, re-query after restart, and never treat a failed HTTPS poll during loading as grounds for destructive recovery. Game-server process, management access, save-loaded and playable client readiness remain different observations. Native HealthCheck evaluates tick health, not successful player join.

### Authority and control planes

First-run claiming uses separate InitialAdmin and subsequent admin identity. Player/client password admission is separate from administrator access; player credentials may yield short-lived account-bound authentication tokens, while publisher recommends non-expiring third-party Application Tokens issued from console. Protect, rotate and revoke application credentials; a broad native token is not evidence of fine-grained authorization. Use trusted TLS, explicit enrollment of self-signed identity (or a verified managed certificate), reject unexpected certificate changes, never silently disable verification. A port-keyed binary identity/settings save stores credential-related material, certificate identity and boot session target; resetting it can reset the entire server claim and identity in addition to password. See S4/S6. Native API mutation success can be asynchronous, include empty bodies, or represent error; return to status/target observation before marking completion. Native roster metrics do not prove individual ban/kick or user-role APIs.

### Persistent factory and settings scope

A server can store multiple named sessions containing named save versions, but selects one live world at a time. Autoload target controls the next startup independently; loading/creating a world may interrupt management and change the autoload target (verify current behavior). Save headers carry formats/build and flags, including modded/third-party-edited and creative state. The install-relative INI tree, account-relative world/save and blueprint paths, port-keyed server settings/identity save, TLS override keys, logs and optional extension data have different life cycles. Resolve actual user/service context, not merely the installation root. Server options may have separate pending values; edits to INIs during a running server may be lost upon graceful writeback. Native rotation of autosaves is not a recoverable independent backup.

Current UI calls Advanced Game Settings **Creative Mode** (1.2 rename), while existing API identifiers use advanced settings terminology. Enabling Creative Mode is irreversible on that saved world and disables achievements; applying advanced settings to a normal save can enable it implicitly. Both per-player and world-wide options exist; some changes are creation-only. Preserve a prior unmodified backup, expose irreversible transition explicitly, and verify precise scope rather than treating it as a reversible global config toggle.

A late-stage factory's main-thread work, replication, object count, save size and load time can dominate resources even on multicore machines; configured tick ceiling is not actual performance. Native telemetry is limited. Optional Satisfactory Mod Loader, Mod Manager, ficsit-cli and Ficsit Remote Monitoring expose separate extension profiles with their own dependencies, ports, executable code, permissions and performance. Optional wrapper may change defaults, regenerate config, update game at start and back up only a subset of state. No wrapper or mod is selected.

## Grouped candidate inventory

**109 groups:** 75 C (potential generalizable operational concern), 34 K (conditional or profile-specific). Labels are provisional discovery classifications, not finalized architecture. Acceptance is a future validation observation, not a passed test; individual source options/endpoints are indexed independently and are not added to these group counts.

| ID | Class | Capability | Observable acceptance condition | Evidence |
|---|---|---|---|---|
| SAT-001 | C | Dedicated software acquisition | Acquire authorized Windows/Linux x64 dedicated server separately from client; record channel and artifact identity. | S1,S2 |
| SAT-002 | C | Steam package and branch identity | Track app 1690800, selected depot, branch, manifest/build and actual game changelist separately. | S2 |
| SAT-003 | K | Alternative acquisition channels | Verify Steam GUI, anonymous SteamCMD and Epic distribution independently; do not assume identical update mechanisms. | S1 |
| SAT-004 | C | Native host prerequisites | Verify x64 OS/libraries, executable permissions, storage and host CPU on actual selected Windows/Linux profile. | S1,S2 |
| SAT-005 | C | Launch context | Record installation root, platform executable, CLI, working directory and service user. | S1,S2 |
| SAT-006 | C | Host capacity planning | Measure memory, CPU, storage and network under late-world and concurrent instance pressure, not only empty-server baseline. | S1,S7 |
| SAT-007 | C | Independent instances | Allocate separate writable state roots and actual ports; protect sessions, credentials and logs against accidental sharing. | S1,S6 |
| SAT-008 | C | Artifact verification | Verify installation and manifest consistency, distinguish repair from upgrade and preserve locally acquired version evidence. | S1,S2 |
| SAT-009 | C | Controlled updates | Compare branch build and changelist with client/extension compatibility; stage binaries, preserve state and report failure. | S2,S3 |
| SAT-010 | C | Release channel drift | Handle public and experimental labels independently even when they point to the same observed build; do not assume downgrade availability. | S2,S3 |
| SAT-011 | C | Client compatibility | Confirm matching network changelist and authorized PC clients through Steam/Epic; distinguish platform-specific online identity. | S1,S3 |
| SAT-012 | K | Crossplay boundary | Distinguish console/PC hosted multiplayer from PC-only dedicated servers; confirm no console join or cross-platform save progression claim. | S3 |
| SAT-013 | C | Game and HTTPS listener | Track TCP and UDP game endpoint, actual bound port and reachability; game messaging is not a separate arbitrary management port. | S1,S4 |
| SAT-014 | C | Standard port collision | Verify increment behavior and actual adopted port when intended one is occupied; check settings filename follows chosen identity. | S1,S5 |
| SAT-015 | C | Reliable messaging listener | Validate separate TCP reliable endpoint in 1.1+; explicit-port collision produces initialization failure, while implicit allocation uses a configured range. | S1,S5 |
| SAT-016 | K | NAT and external reliable port | Separate internal/external reliable port mapping and primary-port same-number restriction; test end-to-end. | S1,S5 |
| SAT-017 | K | IPv4/IPv6 and interface binding | Validate multihome, route/bind behavior and packet routing options for selected OS and network. | S1,S5 |
| SAT-018 | C | Firewall and reachability | Check each protocol independently; report missing reliable port even if API and initial handshake work. | S1,S5 |
| SAT-019 | K | Historical port profiles | Distinguish early access port sets, 1.0 single paired TCP/UDP port and 1.1+ reliable messaging; no stale blanket firewall rules. | S1,S5 |
| SAT-020 | C | Server registration and display name | Record address and independently assigned name; do not imply discoverability by public directory. | S1,S4 |
| SAT-021 | C | HTTPS certificate identity | Validate explicit trust of generated certificate or provisioned PEM key/chain; detect changes and expiry/time mismatch. | S4 |
| SAT-022 | C | Secret handling | Protect admin/client passwords, auth/app tokens, server secret, certificate keys and settings save; redact audit/log data. | S4,S6 |
| SAT-023 | C | Unclaimed bootstrap state | Detect first-run unclaimed state; prevent unintended claiming by unauthorized clients; require operator consent and secure initial access. | S1,S4 |
| SAT-024 | C | Claim transaction | Validate InitialAdmin bootstrap flow, new name/password, new token and re-query state; ensure no partial/no-op claim mistaken for success. | S4 |
| SAT-025 | C | Admin versus player passwords | Manage distinct privileged and admission credentials; reject same-password settings if API does; no plaintext outside authenticated TLS. | S1,S4 |
| SAT-026 | C | Player token lifecycle | Distinguish short-lived account-bound game tokens and privilege levels; revalidate after expiry or password change. | S4 |
| SAT-027 | C | Third-party application tokens | Use scoped operational access controls around server-issued non-expiring app token; generation, validation, revocation and secure storage; no assumed native granular scopes. | S4 |
| SAT-028 | C | Credential rotation | Verify invalidation of earlier client/admin credentials according to operation and current build; replace cached token after admin change. | S4 |
| SAT-029 | C | Credential recovery boundary | Recover server identity from backup or controlled settings reset; warn about loss of name, passwords, autoload and TLS trust. | S4,S6 |
| SAT-030 | K | Local authentication bypass hazard | Recognize insecure loopback access switch; never enable automatically or infer localhost is trusted in all deployments. | S4 |
| SAT-031 | C | Native privilege model | Distinguish NotAuthenticated, Client, Administrator, InitialAdmin and APIToken; assert effective permissions per function. | S4 |
| SAT-032 | C | External identity and admission | Validate Steam/EOS accounts and genuine client join separately from management credentials; avoid assuming native roster/account editing. | S1,S9 |
| SAT-033 | C | Lifecycle readiness | Separate absent process, startup, idle/no loaded save, loading, playing, paused and failure; verify actual join. | S1,S4 |
| SAT-034 | C | Lightweight query availability | Poll UDP status while HTTPS is blocked by save/map load; recognize loss, retry and timeout without false crashes. | S4,S5 |
| SAT-035 | C | Query protocol compatibility | Validate envelope version, cookie correlation, endian/bounds and build metadata; ignore unsupported substate IDs safely. | S5 |
| SAT-036 | C | Change tracking | Use observed substate revisions for game state, server options, advanced settings and save collection; reconcile on restart/counter wrap. | S5 |
| SAT-037 | C | Modded-server discovery | Inspect modded flag and custom substate reservations; verify mod profile before compatibility claims. | S5 |
| SAT-038 | C | Native API transport | Verify HTTPS JSON function envelope, selected release, media/compression behavior and status/response interpretation. | S4 |
| SAT-039 | C | Health versus readiness | Distinguish healthy/slow tick-based HealthCheck from world loaded and client joinable; identify normal loading absence. | S4 |
| SAT-040 | C | Game state observations | Retrieve active session, connected-player count, tech tier, milestone/phase, duration, paused state and average tick rate as exposed. | S4 |
| SAT-041 | C | Current and pending settings | Keep effective values and pending restart/session values separate; reconcile after transition rather than optimistic success. | S4 |
| SAT-042 | C | Async request completion | Treat accepted load/change and temporary API loss as operation in progress; observe actual loaded target or failure. | S4 |
| SAT-043 | C | Error handling and schema discrepancies | Check empty success, JSON errors even when HTTP status suggests success, file responses and version casing; no unsafe retries of mutations. | S4 |
| SAT-044 | C | Background process supervision | Separate manual console launch, service-managed start and intentional stop from unexpected failure. | S1,S7 |
| SAT-045 | C | Graceful shutdown | Explicitly save and verify before shutdown; distinguish API Shutdown, console stop aliases and OS signals; don't assume shutdown saves. | S1,S4,S7 |
| SAT-046 | C | Restart semantics | Respect supervisor restart policy versus requested stop; allow stopped maintenance window and verify post-restart state. | S1,S7 |
| SAT-047 | C | Maintenance scheduling | Distinguish in-game daily restart clock from wrapper/OS schedule and verify time zone, save behavior and user warnings. | S1,S7 |
| SAT-048 | C | Crash and hang response | Collect logs, dumps and health/process evidence; bounded retry, avoid resetting worlds or deleting evidence. | S1,S7 |
| SAT-049 | C | Log and crash policy | Track log location/rotation and opt-in crash upload; redact tokens, IPs, names and private paths. | S1,S7 |
| SAT-050 | C | Simulation pause | Verify pause while no players versus running process/API and game duration; test unpause on join and behavior during startup. | S4,S7 |
| SAT-051 | C | Autosave interval | Distinguish minutes UI versus seconds console/API; verify actual cadence, off state and performance cost. | S4,S7 |
| SAT-052 | C | Save on disconnect | Test selected option for individual/last disconnect on target profile; do not conflate with shutdown save. | S4,S7 |
| SAT-053 | C | Rotating autosaves | Configure and verify oldest-slot rotation, count and name per session; separate rotating autosave from external backup. | S7 |
| SAT-054 | C | New session creation | Validate session name, map/start location and supported onboarding behavior; immediate load may suspend API. | S4 |
| SAT-055 | K | Map/custom session parameters | Require supported map package and mod-only URL options, reject unvalidated paths and plugin-specific arguments. | S4 |
| SAT-056 | C | Session vs save identity | Enumerate multiple sessions and save files, current selection and identifiers; preserve grouped headers independently of filenames. | S4,S6 |
| SAT-057 | C | Autoload intent | Set next-boot session separately from current live session; verify latest member chosen on restart. | S4 |
| SAT-058 | C | Named manual save | Trigger selected live world save, observe completed file/header and sanitized effective name before claiming success. | S4 |
| SAT-059 | C | Load an existing save | Select named save and verify new active session, map and game readiness after load; never silently change Creative Mode. | S4 |
| SAT-060 | C | Upload without activation | Validate upload multipart, payload/file integrity, version and resulting stored save; keep current world unchanged unless explicitly requested. | S4 |
| SAT-061 | C | Upload with activation | Treat optional immediate load as separate mutation; protect active session, verify resulting world after management interruption. | S4 |
| SAT-062 | C | Remote save download | Validate successful binary attachment vs JSON error, checksum, length and expected save identity. | S4 |
| SAT-063 | C | Delete individual save | Confirm selected file, precondition and backup; account for name sanitization and active/autoload dependencies. | S4 |
| SAT-064 | C | Delete entire session | Warn all saves in selected session affected; require explicit destructive authorization and recoverable copy. | S4 |
| SAT-065 | C | World and player state boundary | Capture persistent factory, shared progression and player-associated data included in world save; don't treat optional blueprints as automatically included. | S6 |
| SAT-066 | C | Save version metadata | Inspect save format/build, map, session, timestamp, duration, modded/edited/creative flags; fail closed on incompatible upload. | S6 |
| SAT-067 | C | Blueprint persistence | Discover separate blueprint directory and session organization; verify backup and recovery of blueprint files independently. | S6 |
| SAT-068 | C | Server identity persistence | Identify port-keyed ServerSettings binary with credentials/cert/autoload; protect and restore separate from game save. | S6 |
| SAT-069 | C | Service-account-dependent paths | Resolve Linux home, Windows interactive/system/service profile roots and actual install-relative INIs; don't assume interactive user path. | S6,S7 |
| SAT-070 | C | Config writeback | Allow graceful first boot/shutdown to materialize INIs; stop before editing; verify changes do not get overwritten. | S7 |
| SAT-071 | C | Backup consistency boundary | Coordinate explicit save completion, stop/quiesce or validated stable file copy plus identity/config/mod/blueprint data. | S6,S7 |
| SAT-072 | C | External backup retention | Preserve immutable backup manifests, storage budget, encryption and recoverability independent of native autosave rotation. | S6 |
| SAT-073 | C | Isolated restore | Restore world, blueprint, identity/config/extension dependencies on isolated instance; compare progress/player data before replacement. | S6 |
| SAT-074 | C | Migration and rollback | Preserve original saved format and selected binary/mod set; use copy for upgrades, reject unknown downgrade/writeback. | S2,S6 |
| SAT-075 | C | Schema and effective config | Discover actual typed option IDs and value serialization, file sections, layer precedence and mutability; preserve conflicting evidence. | S4,S7 |
| SAT-076 | C | INI and CLI overrides | Separate installation defaults, generated file state, launch override and API applied/pending settings; test effective values. | S4,S7 |
| SAT-077 | C | Player limit tuning | Validate configurable cap and actual slots; default four tuned players, higher limits not guaranteed stable. | S4,S7 |
| SAT-078 | K | Network quality presets | Discover levels and pending change behavior; measure bandwidth versus frame/tick performance. | S7 |
| SAT-079 | K | Network timeout ranges | Configure initial versus established connection timeouts by layer; validate units and actual reliable messaging behavior. | S7 |
| SAT-080 | K | Tick rate bounds | Distinguish configured upper limit, actual average tick rate and client tick controls; test under representative simulation. | S7 |
| SAT-081 | K | Object count limit | Track Unreal object pressure and version-dependent GC limit; do not increase blindly or assume memory safety. | S7,S10 |
| SAT-082 | K | World streaming | Record server streaming config and active/unloaded simulation effects; test resource tradeoffs and data visibility. | S7,S10 |
| SAT-083 | C | Resource monitoring | Observe process CPU (including main-thread pressure), memory, disk, saves, bandwidth and tick rate; avoid idle benchmark extrapolation. | S1,S7 |
| SAT-084 | C | Large factory performance | Measure progression-dependent simulation/replication, logistics, inventory and save/load growth; include timeouts under load. | S6,S7 |
| SAT-085 | K | Seasonal event controls | Distinguish active seasonal content toggle, disable launch argument and conflicting historical config keys; validate persistence and restart requirements. | S7 |
| SAT-086 | K | Weather preset | Identify supported values from exact selected build; distinguish game world settings from server hardware telemetry. | S7 |
| SAT-087 | C | Telemetry consent | Separate gameplay data from crash reporting and telemetry identifiers; expose privacy impact and avoid automated opt-in. | S3,S7 |
| SAT-088 | K | Creative Mode transition | Require explicit irreversible save-level opt-in and backup; applying advanced settings can activate it, disabling achievements. | S4,S8 |
| SAT-089 | K | World-wide creative rules | Validate global gameplay, progression, creature and factory rules separately from per-player rules; no assumption all are API-settable. | S8 |
| SAT-090 | K | Player-specific creative rules | Discover flight, build cost, inventory, item grant, invulnerability scope and individual authority; not universal server settings. | S8 |
| SAT-091 | K | Creative progression actions | Distinguish starting-tier creation-only choice and existing-world phase/unlock actions; verify irreversible consequences. | S8 |
| SAT-092 | C | Native console authority | Expose known read-only vs modifying administrative commands; explicit authorization for arbitrary command execution, token revocation and world mutations. | S4 |
| SAT-093 | K | Moderation limits | Record documented player counts/password admission versus unevidenced native ban/kick/individual roster management; don't invent commands. | S1,S4 |
| SAT-094 | K | Mod-loader profile | Pin SML, game build and WindowsServer/LinuxServer artifacts; verify vanilla/modded compatibility and actual loaded state. | S9 |
| SAT-095 | K | Mod manager access | Distinguish SMM3 and ficsit-cli, local files, secure remote transfer and permissions; do not expose file operations beyond target install. | S9 |
| SAT-096 | K | Mod dependencies and manifests | Preserve mod reference, versions/dependencies, required-on-client/server and artifact hashes/license; match player profile where required. | S9 |
| SAT-097 | K | Mod update and removal | Stop server without auto-restart, prevent game update until compatible, stage test and preserve save/extension config. | S9 |
| SAT-098 | K | Modded save recovery | Verify mod-dependent persistent classes/assets and version constraints; never normalize unsupported save by dropping required content. | S9 |
| SAT-099 | K | Optional wrapper configuration | Track wrapper environment and CLI/INI translation independently of native defaults; validate actual applied values. | S10 |
| SAT-100 | K | Wrapper update and backup behavior | Assess update-on-start, skip update override, partial install detection, backup timing/scope and crash-loop retention guards. | S10 |
| SAT-101 | K | Wrapper bootstrap and credentials | Audit first-claim optional env flow; distinguish ignored variables after claim, secret exposure and TLS-validation limitations. | S10 |
| SAT-102 | K | Wrapper mounts and shutdown | Verify mapped state, service UID/GID, healthcheck semantics, graceful signal forwarding and log pruning; no wrapper selected. | S10 |
| SAT-103 | K | Optional factory telemetry API | Distinguish FRM's HTTP/WebSocket and game-port extension from native administration; enforce independent authorization and load budget. | S11 |
| SAT-104 | K | Factory production/power/inventory telemetry | Discover optional telemetry for machines, resource/power networks, inventory and throughput; keep world data private. | S11 |
| SAT-105 | K | Optional world/player/mod data | Discover map/location, transport, research, session/player/chat and mod metadata; distinguish privacy and in-game state from host metrics. | S11 |
| SAT-106 | K | Optional world mutation controls | Gate FRM power/factory/setting, chat and world marker writes separately from read access; require target and audit. | S11 |
| SAT-107 | K | Optional event subscriptions and external integrations | Evaluate WebSocket polling rate, webhook URLs/events and serial hardware; validate consent, secrets and reachability. | S11 |
| SAT-108 | K | FRM configuration migration | Track 1.2 move to dedicated-prefixed GameUserSettings entries; distinguish old ignored files and inconsistent docs; verify effective values. | S11 |
| SAT-109 | C | Public distribution boundary | Keep authorized game binaries, player accounts, saves, mod content and secrets outside PSMS source/public release; no unsupported claims. | S1,S3,S9 |

## Outstanding exact-version and runtime coverage

- Acquire authorized exact native packages on Linux/Windows during implementation; preserve Steam manifest/changelist, shipped API specification, actual configuration baselines, console help, supported client profile and dependencies. No packages acquired in this pass. Confirm native admin/roster/moderation gaps rather than invent methods.
- Test first claim, token/credential behavior and revocation, certificate changes, pending setting transitions, UDP/HTTPS loading, reliable messaging allocation, external address mappings, empty/paused world, actual player connection, intentional stop/restart vs crash and supervisor policy.
- Validate save headers, load/upload/delete/autoload semantics, autosave rotation/cadence, explicit save durability before stop, snapshot boundaries, backup and isolated restoration of all world, player, blueprint, config, identity and mod data. Verify Creative Mode before/after and achievement consequences on isolated saves.
- Exercise representative late factory simulation, concurrent deployments, native OS hosts, resource limits and large upload/download. Reconcile conflicting default intervals, restart time semantics, seasonal control naming and config/path precedence; current exact player cap, mod compatibility, API extensions and wrapper behavior remain uncertified.
- Assess actual SML/mod manager artifacts and required server/client dependency profiles; test FRM only if selected, with separate read/mutation authority, valid TLS, secrets, rate limits and event/privacy controls. No license or distribution approval follows from documentary evidence.

## PSMS comparison boundary

Retain these candidates and detailed identifiers through the full simultaneous comparison, with explicit unsupported/unknown states. Do not choose a topology, adapter schema, runtime, host, preferred distribution, UI or implementation from this game alone. Owner's twenty-one-family discovery gate, initial AzerothCore/FFXI validation cohort, one-active-logical-deployment personal preference and other operators' possible concurrent deployment are unchanged. Public positioning remains game-independent private-server management.

## Evidence record

Sources examined 2026-12-18. Upstream software repositories are pinned where directly inspected; the wiki is community-maintained even though it is the official wiki. Its API pages reproduce shipped documentation with community corrections. Wiki pages were accessible through indexed excerpts, not a complete direct page fetch. Reconcile everything with the exact authorized installed server in later validation.

- **S1** [Official Satisfactory Wiki: dedicated servers](https://satisfactory.wiki.gg/wiki/Dedicated_servers) and [history](https://satisfactory.wiki.gg/wiki/Dedicated_servers/History). Includes versioned native deployment, console examples, admission, save/identity paths, port and service behavior.
- **S2** [SteamDB dedicated server app metadata](https://steamdb.info/app/1690800/), [depots and public/experimental branches](https://steamdb.info/app/1690800/depots/), [launch metadata](https://steamdb.info/app/1690800/config/), [December 15 build evidence](https://steamdb.info/patchnotes/27395949/). Secondary metadata, not direct depot installation.
- **S3** Coffee Stain publisher sources: [1.2.5.3 announcement](https://store.steampowered.com/news/app/526870/view/688650672310061611), [1.1 dedicated port updates](https://store.steampowered.com/news/posts/?appgroupname=Satisfactory&appids=526870&enddate=1752769155&feed=steam_community_announcements), [official support/crossplay FAQ](https://www.satisfactorygame.com/support/). Wiki mirrors [1.2.5.3](https://satisfactory.wiki.gg/wiki/Patch_1.2.5.3), [1.2.5.1](https://satisfactory.wiki.gg/wiki/Patch_1.2.5.1).
- **S4** [HTTPS API reference](https://satisfactory.wiki.gg/wiki/Dedicated_servers/HTTPS_API), [pinned third-party OpenAPI spec](https://github.com/satisfactory-oas/spec/tree/c23293a30efe0bf0bd47123241af03519bea259b/spec), [pinned independently implemented client](https://github.com/DJWoodZ/satisfactory-dedicated-server-https-api-client/blob/2cdb7cf7bebf23e0677aa613acf7c5f70bc1d49b/src/APIClient.js). Exact installed CommunityResources/DedicatedServerAPIDocs.md remains to be obtained. OAS examples are older, not a verified latest schema.
- **S5** [Lightweight Query API reference](https://satisfactory.wiki.gg/wiki/Dedicated_servers/Lightweight_Query_API), S1 and S3 port behavior.
- **S6** [Save format and settings file](https://satisfactory.wiki.gg/wiki/Save_file_format), S1 save and blueprint paths, S4 save management.
- **S7** [Configuration files](https://satisfactory.wiki.gg/wiki/Dedicated_servers/Configuration_files), S1 server UI/console, S3 port updates, secondary [November settings observations](https://fwg.world/guides/satisfactory-server-settings), [configuration/UI options](https://wiki.indifferentbroccoli.com/en/Satisfactory/ConfigureServerSettings), [console option leads](https://haptic.gg/support/games/satisfactory/console-commands). Preserve disagreements and validate values, ranges and shutdown assumptions.
- **S8** [Creative Mode reference and history](https://satisfactory.wiki.gg/wiki/Creative_Mode); S4 advanced-settings methods and examples.
- **S9** Satisfactory Modding community [dedicated-server setup](https://docs.ficsit.app/satisfactory-modding/latest/ForUsers/DedicatedServerSetup.html), [hosting considerations](https://docs.ficsit.app/satisfactory-modding/latest/CommunityResources/ServerHostSmmInfo.html), [SML](https://github.com/satisfactorymodding/SatisfactoryModLoader), [SMM](https://github.com/satisfactorymodding/SatisfactoryModManager), [ficsit-cli](https://cli.ficsit.app/); official client/console compatibility S3.
- **S10** Optional third-party Docker wrapper formerly wolveix, now robtme: [pinned source](https://github.com/robtme/satisfactory-server/tree/d6bd11d2975e343f0943d7654401e5afad72a321), including Dockerfile, init.sh, run.sh, healthcheck.sh and README. Static source observation, not a certified image or recommendation.
- **S11** Optional Ficsit Remote Monitoring mod (FRM): [pinned documentation](https://github.com/porisius/FicsitRemoteMonitoring/tree/70aba33d3b0ceef727b54c12678a295b4221b9ad/docs/modules/ROOT/pages), [live documentation](https://docs.ficsit.app/ficsitremotemonitoring/latest/index.html). Includes read/write indexes, dedicated server API integration, current/legacy configuration, authentication, webhooks, WebSocket and serial. Not part of vanilla API. Exact installed mod version/compatibility unverified.
