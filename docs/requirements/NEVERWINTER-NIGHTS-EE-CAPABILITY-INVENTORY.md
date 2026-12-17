# Neverwinter Nights: Enhanced Edition — capability inventory

2026-12-16. Grouped documentary requirements discovery; no deployment or architecture approved. C common, O optional reusable, N NWN-specific. Reference dedicated package 8193.37-17 (publisher index 2025-10-07, SHA256 sidecar available; package not downloaded). NWNX master README identifies 8193.37.17 v89 and MD5 0fa8c362e21f38321ec8fb9f6d885949, but links release build8193.37.13-HEAD: do not conflate master and release. Native Windows/Linux official server, optional Linux NWNX (Windows WSL/container). No PS3 claim.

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

## Coverage boundary

58 groups (18 C, 14 O, 26 N). Grouped documentary coverage recorded. Proprietary binary help and generated settings schema not executed/extracted; complete per-plugin API catalogue, exact package hash, current console/mobile compatibility, licensing terms, performance limits and runtime acceptance remain unverified. No deployment performed. These gaps must remain visible in comparative review; do not claim exhaustive option-level discovery. Next target Conan Exiles only after owner accepts this coverage boundary.

## Additional configuration and identity evidence

Publisher patch announcement (https://store.steampowered.com/news/posts/?appids=704450&enddate=1569946700) confirms fully qualified NWN_CONFIG_SET_key environment overrides, embedded TOML schema, legacy INI import and persistent cryptographic_secret in user home. Preserve server identity securely across recovery; never clone it into unrelated instances without explicit intent. Add NWN-59 (N): server cryptographic identity lifecycle; acceptance: restore intended identity without exposing secret or duplicating across independent worlds. Add NWN-60 (N): schema-driven configuration and legacy migration; acceptance: retain original INI, inspect generated schema and distinguish effective overrides from persisted settings. Community command reference https://nwn.wiki/pages/viewpage.action?pageId=53672645 additionally documents banip and bankey; saved slots 0 and 1 reserved. Conflicting oneparty meanings remain unresolved. Reference https://dustbowl.games/knowledgebase/nwn-ee-server-configuration reports precedence file < environment < CLI; publisher confirms environment override but exact precedence requires binary verification. Total now 60 candidate groups (18 C,14 O,28 N). Status remains open; no next game started.
