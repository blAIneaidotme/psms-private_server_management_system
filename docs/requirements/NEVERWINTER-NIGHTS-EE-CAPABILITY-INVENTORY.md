# Neverwinter Nights: Enhanced Edition — capability inventory

2026-12-16. **Grouped documentary requirements discovery complete: 83 candidate groups.** No deployment or architecture approved. C common, O optional reusable, N NWN-specific. Reference dedicated package 8193.37-17 (publisher index 2025-10-07; archive retrieved and SHA-256 verified, Linux binary help and generated 91-key schema inspected in isolated scratch). See final closure and linked evidence below; intermediate observations are retained as history. NWNX master README identifies 8193.37.17 v89 and MD5 0fa8c362e21f38321ec8fb9f6d885949, but links release build8193.37.13-HEAD: do not conflate master and release. Official native Windows/Linux/macOS server (all three confirmed in verified archive), optional Linux NWNX (Windows WSL/container). No PS3 claim.

## Evidence and operational boundaries

- Publisher package index https://nwn.beamdog.net/downloads/ ; official product https://www.beamdog.com/games/neverwinter-nights-enhanced/ ; official Docker lead https://hub.docker.com/r/beamdog/nwserver/ . Acquire separately, verify entitlement/license and hashes; do not redistribute game assets. 64-bit server since 8193; folder names can be misleading. Toolset Windows only. Exact host minimums and current client platform matrix not established; benchmark module-specific load.
- https://nwn.wiki/pages/viewpage.action?pageId=77037574 and https://dustbowl.games/knowledgebase/nwn-ee-server-configuration : settings.tml, CLI precedence, userdirectory isolation; environment override reported by secondary source, verify exact key syntax. Edit stopped because exit can overwrite file. CLI: module, nwsyncurl, userdirectory, adminpassword (documented unused by community help), servername, publicserver, reloadwhenempty, port, maxclients, minlevel, maxlevel, pauseandplay, pvp, servervault, elc, ilr, gametype, oneparty, difficulty, autosaveinterval, playerpassword, dmpassword. UDP 5121 typical; public listing distinct from direct reachability. Community sources disagree on some defaults and oneparty semantics; use installed help/schema and test rather than hardcode. Quiet mode may disable interactive console; no confirmed native RCON/REST. Windows GUI and Linux stdin are separate surfaces.
- Console documented status, clientinfo, kick, listbans, minlevel, maxlevel, pauseandplay, elc, ilr, oneparty, difficulty, autosaveinterval, playerpassword, dmpassword, adminpassword, servername, help, say. Verify exact syntax and additional commands on build. GUI supports save/load and moderation. DM authority and host authority distinct; do not expose raw script evaluation as routine operations. Passwords in arguments may leak.
- https://www.beamdog.com/news/patch-819315-neverwinter-nights-enhanced-edition/ : native SQLite campaign databases in database/, module database in savegame, character database in BIC or savegame. Legacy CodeBase conversion on module startup documented in 8193 patch notes https://nwn.wiki/spaces/NWN1/pages/60982619/1.79.8193 . Preserve original before migration. Servervault vs local vault, savegame vs module template, external stores and custom scripts are distinct. https://forums.beamdog.com/discussion/74304/migrating-old-servervault : oldservervault and oldservervault.2da identity mapping; historical procedure requires build validation. https://nwn.wiki/pages/viewpage.action?navigatingVersions=true&pageId=114229254 : optional character BAK and name mapping. Backup stopped or use validated coordinated snapshots including SQLite WAL where applicable; verify isolated restore, character ownership and module state.
- https://nwn.wiki/spaces/NWN1/pages/38174969/NWSync and https://nwn.wiki/spaces/NWN1/pages/38175018/NWSync%2BSetup%2BGuide : client content delivery, valid HTTP(S) URL, manifest and content must match module; client-specific size limits vary. https://github.com/niv/neverwinter.nim : nwn_nwsync_write/print/fetch/prune, resource inspection and compiler. Pruning is destructive; retain rollback manifests. HAK/TLK, override/development and module resources need independent provenance. Do not assume console clients support arbitrary content.
- NWNX upstream https://github.com/nwnxee/unified : native LD_PRELOAD, Linux only; import NWScript.zip and recompile after update. Native loads plugins by default unless skipped; container skips all except log redirector by default. Core skip, load path, skip all, log level, experimental, locale, shutdown script, custom resource priority, hard exit and crash handler controls. Console runscript/eval/evalx/loglevel/logformat. SQL plugin supports MySQL/PostgreSQL/SQLite, credentials, query metrics, encoding; port setting documented MySQL only. Redis optional pubsub and script callbacks; Profiler optional main loop, pathing, scripts and tick metrics. Administration plugin offers scripted password/player controls, not proof of remote API. Compose example mounts /nwn/home and /nwn/run/logs.0, stdin/tty, UDP 5121, restart unless-stopped. Pin images and verify actual shutdown behavior. GPL-3.0 NWNX separate from proprietary server license.

## NWNX source evidence (master snapshots, blob hashes)

- README.md 6a97b13de9724f3e1d96dd81e106b4a63e2dfc0a
- Core/README.md 627fb323abd7fe03a1ad060145c9c83db5f67829
- Plugins/Administration/README.md b9ad0ce6cafae34c1ca0627e94fb221c5cc2949d
- Plugins/SQL/README.md 821612d0c0afbfa1b217b12adb79d440f9111196
- Plugins/Redis/README.md 2d24ae1d0778af161864e48808e4c6ca6fdc2ce5
- Plugins/Profiler/README.md 5278789b3c8abe7d2471decf242039cea0ff4be1
- Plugins/ServerLogRedirector/README.md aa66876a5ac8ca068cea83a6c494567a2e278fb0
- docker-compose.yml 071ebb118ab0d746d9e9722b697ec441eb01aee0

## Capability groups

| ID | Type | Capability | Prospective acceptance |
|---|---|---|---|
| NWN-01 | C | Authorized server acquisition | Record package origin and SHA256 |
| NWN-02 | C | Build identity | Match executable and client profile |
| NWN-03 | C | Host prerequisites | Validate OS ABI and dependencies |
| NWN-04 | C | Instance isolation | Separate user directory and endpoints |
| NWN-05 | C | Configuration inspection | Capture effective settings and provenance |
| NWN-06 | C | Secret handling | Redact passwords from logs and process arguments |
| NWN-07 | C | Start | Confirm process creation |
| NWN-08 | C | Readiness | Confirm module loaded and query responds |
| NWN-09 | C | Graceful stop | Verify saves and process exit |
| NWN-10 | C | Forced stop | Explicitly authorize possible loss |
| NWN-11 | C | Restart | Verify same intended module and state |
| NWN-12 | C | Resource monitoring | Measure CPU RAM disk and network |
| NWN-13 | C | Logs | Collect per-instance logs |
| NWN-14 | C | Population | Compare player count with server status |
| NWN-15 | C | Moderation | Audit kick and ban changes |
| NWN-16 | C | Backup | Capture declared persistent resources |
| NWN-17 | C | Restore | Verify isolated restoration |
| NWN-18 | C | Update rollback | Retain compatible prior binaries and state |
| NWN-19 | O | Container hosting | Pin image and persist mounts |
| NWN-20 | O | Public listing | Verify external registration separately |
| NWN-21 | O | Direct connection | Verify reachability independently |
| NWN-22 | O | Admission passwords | Rotate and verify access |
| NWN-23 | O | Player identity | Use stable identity not display name alone |
| NWN-24 | O | Live configuration | Verify effective and persisted settings |
| NWN-25 | O | Scheduled saves | Validate save completion |
| NWN-26 | O | Announcements | Verify delivery via supported interface |
| NWN-27 | O | External SQL | Discover engine and schema dependencies |
| NWN-28 | O | External key-value service | Track Redis persistence and pubsub |
| NWN-29 | O | Metrics | Verify configured exporter and data flow |
| NWN-30 | O | Script execution | Restrict arbitrary code to explicit authority |
| NWN-31 | O | Content distribution | Publish versioned content and verify download |
| NWN-32 | O | Multiple host profiles | Validate native and compatibility environments separately |
| NWN-33 | N | Module selection | Resolve exact mod file and dependency set |
| NWN-34 | N | Module reload | Separate reset from process restart |
| NWN-35 | N | Savegame selection | Distinguish fresh module from saved campaign |
| NWN-36 | N | Server vault | Track BIC files and public key ownership |
| NWN-37 | N | Local vault | Flag client-controlled state outside backup |
| NWN-38 | N | Vault migration | Verify old identity mapping and one-time import |
| NWN-39 | N | Character backup | Distinguish BAK from coordinated recovery |
| NWN-40 | N | Campaign SQLite | Capture database directory consistently |
| NWN-41 | N | Module SQLite | Verify persistence in savegame |
| NWN-42 | N | Player SQLite | Verify persistence in BIC or savegame |
| NWN-43 | N | Legacy database migration | Protect original files and authorize conversion |
| NWN-44 | N | Game rule controls | Track PvP difficulty level restrictions ELC ILR party pause |
| NWN-45 | N | DM authority | Separate DM login from infrastructure administration |
| NWN-46 | N | NWSync manifest generation | Match module and content manifest |
| NWN-47 | N | NWSync publication | Validate URL and manifest resource availability |
| NWN-48 | N | NWSync pruning | Preserve retained manifests and rollback resources |
| NWN-49 | N | Resource precedence | Inventory hak tlk override development and custom directories |
| NWN-50 | N | NWNX ABI compatibility | Match supported dedicated executable checksum |
| NWN-51 | N | NWNX plugin activation | Verify effective skip flags and loaded plugins |
| NWN-52 | N | NWNX script rebuild | Reimport matching NWScript and compile module |
| NWN-53 | N | NWNX shutdown hook | Verify hook and persistence outcomes |
| NWN-54 | N | NWNX plugin configuration | Validate per-plugin environment and dependencies |
| NWN-55 | N | NWNX native vs container defaults | Do not assume identical plugin load state |
| NWN-56 | N | Client platform compatibility | Validate build and content constraints per client |
| NWN-57 | N | Module-specific persistence contract | Identify custom scripts and external stores before backup |
| NWN-58 | N | Console capability detection | Verify help output and quiet mode limitations |

## Historical preliminary coverage boundary (superseded by final closure below)

58 groups (18 C, 14 O, 26 N). Grouped documentary coverage recorded. Proprietary binary help and generated settings schema not executed/extracted; complete per-plugin API catalogue, exact package hash, current console/mobile compatibility, licensing terms, performance limits and runtime acceptance remain unverified. No deployment performed. These gaps must remain visible in comparative review; do not claim exhaustive option-level discovery. Next target Conan Exiles only after owner accepts this coverage boundary.

## Historical additional configuration and identity evidence (superseded where noted below)

Publisher patch announcement (https://store.steampowered.com/news/posts/?appids=704450&enddate=1569946700) confirms fully qualified NWN_CONFIG_SET_key environment overrides, embedded TOML schema, legacy INI import and persistent cryptographic_secret in user home. Preserve server identity securely across recovery; never clone it into unrelated instances without explicit intent. Add NWN-59 (N): server cryptographic identity lifecycle; acceptance: restore intended identity without exposing secret or duplicating across independent worlds. Add NWN-60 (N): schema-driven configuration and legacy migration; acceptance: retain original INI, inspect generated schema and distinguish effective overrides from persisted settings. Community command reference https://nwn.wiki/pages/viewpage.action?pageId=53672645 additionally documents banip and bankey; saved slots 0 and 1 reserved. Conflicting oneparty meanings remain unresolved. Reference https://dustbowl.games/knowledgebase/nwn-ee-server-configuration reports precedence file < environment < CLI; publisher confirms environment override but exact precedence requires binary verification. Total now 60 candidate groups (18 C,14 O,28 N). Status remains open; no next game started.

## Final research closure — release-pinned evidence, 2026-12-16

This supersedes earlier provisional statements about the absent package, schema, command list and plugin catalogue; prior text is retained as discovery history. See [Native dedicated server evidence](NWN-EE-NATIVE-SERVER-EVIDENCE.md) and [NWNX plugin and script catalogue](NWNX-EE-PLUGIN-CATALOGUE.md).

- Official package 8193.37-17 obtained and archive SHA-256 confirmed against the publisher sidecar. All three executables individually hashed. The archive includes native Linux x86-64, Windows x86-64 and **macOS x86_64/arm64**; the older Windows/Linux-only inventory was incomplete. NWNX remains Linux-native; WSL/container is a distinct profile, not native Windows support. Linux executable MD5 exactly matches NWNX master; CMake target also 8193.37-17. No executable, game asset or secret committed.
- Help executed in scratch; root data location corrected to bin/linux-x86. Offline first-run initialization with network syscalls denied produced a generated TOML with **91 populated settings and 91 schema bindings**, 15 deprecated bindings and four globally deprecated INI entries. Defaults include max players 6 (schema range 1–255), automatic reset on empty true, public listing true, autosave disabled, level bounds 1–40, and UDP port setting 5121. No live world launched because package contains no playable module. A previously inferred readiness statement is not established by this check. 27 native startup options plus help, and 33 distinct interactive command names (including exit/quit alias) recovered from verified executable; interactive commands not executed against a module. Published wiki defaults are superseded for the pinned build by actual schema defaults, including the player cap; CLI single-party polarity is as documented by the exact help (0 single, 1 multiple), opposite server.one-party-only boolean. Exact live precedence/semantics still need a controlled module.
- [NWMaster public JSON API](https://api.nwn.beamdog.net/v1/) supports public listings, lookup by cryptographic identity or IP/port, and observation of requester IP context. This is an external read-only listing/observation interface, not a remote administration API; cannot prove private server readiness. [Relay notes](https://nwn.wiki/spaces/NWN1/pages/77037705/Master%2BServer%2BRelay%2Band%2BNWServer%2BDirect%2BConnect%2BFailure) distinguish UDP direct, NAT traversal and relay, including historically relayed Xbox traffic. Actual UDP/TCP and dependency checks belong to release-specific connectivity tests. No third-party server queried individually. [Current community game options](https://nwn.wiki/spaces/NWN1/pages/38175230/Game%2BOptions) explains auth modes and performance knobs; prefer extracted defaults over older examples and validate actual units/effects.
- [Beamdog console FAQ](https://www.beamdog.com/news/faq-neverwinter-nights-enhanced-edition-switch-xbox-ps4/) and [Xbox multiplayer patch](https://www.beamdog.com/news/multiplayer-patch-xbox-one-neverwinter-nights-enhanced-edition/) document historical Xbox One/Switch cross-play and a limited set of hosted worlds, no console mod or DM tool support, PS4 multiplayer restricted to PlayStation friends (no PC crossplay/select persistent worlds). [iOS launch announcement](https://www.beamdog.com/news/neverwinter-nights-enhanced-edition-launches-ios/) documents iOS/Android/desktop and some Xbox/Switch cross-play. These establish announced platform features, not a guarantee arbitrary self-hosted modules or latest desktop builds work with every client today. Genuine PS3 has no supported profile identified. Qualify release, mobile content/storage constraints, platform services, game entitlement, module and NWSync manifest compatibility separately.
- NWNX exact pinned commit 4674a24f8b3195e6bea782e1cdd0b2ce733b6491: 49 plugin directories, 48 README files and 43 non-test NWScript files enumerated and reviewed through source; 889 unique regex-matched declaration names catalogued, not claimed exhaustive of all language/API bodies or actual plugin execution. GPL-3.0 license text verified. Administration script source identifies immediate shutdown, password reads, ban-list mutations, character deletion, TURD repair, rule reload, game-option mutation, level controls and live NWSync advert; source documents option constants 0–9 as ineffective. Module-name advertisement is not module switch. Named plugins extend persistence, custom rules/content, logging, diagnostics, watchdog, external HTTP/webhooks and script/runtime integration. Many are module-development features whose individual mechanics need not become PSMS UI controls; inventory retains their operational trust and dependency boundaries, without deciding UI or architecture.
- Publisher publicly distributes standalone package without sign-in; this is observed acquisition, not legal permission to bundle or sell binaries, modules or resources. Exact current dedicated-server redistribution/commercial-hosting license terms were not established by available materials; older original-game EULA is not assumed to govern EE. Keep server components vendor-acquired and separate, GPL obligations and vendor/client/content licensing subject to review before implementation/distribution.

### Additional candidate groups (NWN-59 through NWN-83)

| ID | Type | Capability | Prospective acceptance |
|---|---|---|---|
| NWN-59 | N | Server cryptographic identity lifecycle | Restore intended identity securely without accidental cloning |
| NWN-60 | N | Schema-driven configuration and legacy migration | Preserve original INI and distinguish schema defaults, file and overrides |
| NWN-61 | O | External public-list observation | Query official NWMaster endpoint by identity or endpoint; observe registration separately from readiness |
| NWN-62 | N | Master-server admission policy | Verify always/last-known/if-reachable and private-network enforcement under outage; no automatic downgrade |
| NWN-63 | N | Relay and NAT reachability | Distinguish direct UDP, hole punching and relay; check console-specific restrictions |
| NWN-64 | O | Explicit save versus overwrite | Test save slot and forcesave, with reserved slots and overwrite authority |
| NWN-65 | O | Save-and-stop operation | Verify save-and-exit durability before process shutdown is reported successful |
| NWN-66 | N | Online character export | Distinguish export of all active characters from saving world/module or full backup |
| NWN-67 | N | Ban-list identity semantics | Verify add/remove/list for IP, CD key/name, wildcard scope and optional allow-list behavior |
| NWN-68 | O | Script debugger exposure | Discover enable/address/port, maintain access and avoid unintended exposure |
| NWN-69 | O | Native performance instrumentation | Discover Tracy enable/port and validate load/egress before activating |
| NWN-70 | N | Engine resource and timing tuning | Validate cache, message limits, load-vs-game updates, timers, threadpool and idle power settings |
| NWN-71 | O | Database tracing and contention settings | Verify SQLite timeout and profiling, minimize sensitive statement/log retention |
| NWN-72 | N | Remaining legacy INI and alias storage | Inventory path aliases and ban state, distinguish generated TOML from remaining INI |
| NWN-73 | N | NWSync startup manifest pinning | Choose explicit hash versus latest lookup and preserve optional separate HAK advertisement |
| NWN-74 | N | NWSync runtime advertisement | Verify NWNX hash/URL changes affect future clients only and coordinate retained manifests |
| NWN-75 | O | Extension execution/runtime dependencies | Enumerate enabled native plugins, managed assemblies, Ruby and SWIG bindings; validate separate trust/ABI |
| NWN-76 | O | External HTTP and webhook integrations | Inspect egress, credentials, callbacks and audit without granting inbound control |
| NWN-77 | O | Stall watchdog and external restart | Distinguish termination from saved shutdown and authorize restart separately |
| NWN-78 | N | Character deletion and recoverable tombstone | Validate BIC deletion, backup suffix and disconnect impact before approved destructive operation |
| NWN-79 | N | Temporary user resource data repair | Validate targeted TURD removal and resulting starting location; protect persistent character state |
| NWN-80 | N | Live rule-resource reload | Treat NWNX ReloadRules as high-risk maintenance, not ordinary settings refresh |
| NWN-81 | N | Extension rule and option conflicts | Identify ineffective admin options and conflicting level/validation/stacking/resource modifications |
| NWN-82 | O | Batch module script compilation | Track source/output directories, compile options, error handling and exit-on-complete |
| NWN-83 | N | Player naming and display privacy | Distinguish authenticated identity from custom, anonymous and obfuscated display names |

### Documentary completion boundary

**83 candidate capability groups (18 C, 24 O, 41 N).** The independent PSMS requirements discovery pass is complete against the practical documentary scope, supplemented by native package/schema inspection and upstream plugin inventory. This is not certification of all server/client/module combinations, live operational acceptance, Linux vs Windows/macOS runtime parity, exact Windows GUI behavior, effective config precedence, performance capacities, network connectivity, backup/restore or every extension API body. No architecture or deployment is approved; record those release/profile-specific test and licensing gates for cross-game review. Remaining implementation-level validation requires a lawful test module and chosen profile(s); no deployment, user machine modification, or proprietary content redistribution performed. Next in the existing research sequence: Conan Exiles. 
