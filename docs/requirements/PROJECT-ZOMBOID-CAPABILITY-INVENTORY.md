# Project Zomboid — independent capability inventory

**Date:** 2026-12-17  
**Status:** Documentary discovery complete for the selected game-family entry; Build 41, current Build 42, branch, Steam/no-Steam, native OS and optional wrapper subprofiles are not additional selected edition targets. No installation, runtime certification, architecture, deployment or mod adoption approved.

## Primary evidence and scope

- The Indie Stone [42.23 release](https://projectzomboid.com/blog/news/2026/12/build-42-23-released/) December 14 2026; publisher confirms stable 42.23, earlier unmodded 42.22 save forward-load testing and automatic backup on first loading. Mod-specific compatibility is not guaranteed, especially unsupported Java modifications. [Legacy retirement notice](https://projectzomboid.com/blog/news/2026/12/update-on-build-41-and-back-up-betas/) and subsequent release: Build 41.78.21 public client legacy41 has been removed, temporary restricted legacy41backup is the same build but unsupported, no 41-to-42 save loading. 42.19.2/42.21 backups removed, no 42.22 backup because of vulnerabilities. Do not equate client branch availability with dedicated app.
- [SteamDB dedicated server depot metadata](https://steamdb.info/app/380870/depots/), anonymous SteamCMD app 380870; separate authorized client app 108600. Public build 27379959 (December 14), pre-release 27293642 (December 10); branch names/version labels are not exact compatibility identity. Shared 380871 content **6.44 GiB installed / 1.81 GiB download**; Windows 380874 197.20/53.11 MiB and shared redistributables 64.72/23.13 MiB, Linux 380873 208.99/55.66 MiB and redist 106.13/35.03 MiB, macOS 380872 192.96/49.84 MiB. Approximate per-OS totals Windows 6.70/1.88 GiB, Linux 6.75/1.90 GiB, macOS 6.63/1.86 GiB; unfiltered total 7.19/2.02 GiB not a single install. Client, disk overhead, SteamCMD, mods, persistent saves, backup capacity and patch workspace extra. No package downloaded. Native Windows/Linux launcher secondary evidence, Mac depot and script lead not tested. No native ARM, console or PS3 profile established. 
- [December 14 shipped-data secondary extraction](https://pindrop.gg/project-zomboid/dedicated-server) of 145 INI keys and 21 launch flag leads; scripts StartServer64.bat and start-server.sh, Windows shipped -Xms16g -Xmx16g, Linux -Xmx8g in launcher JSON. These are default JVM allocations, not minimum hardware requirements; no authoritative current dedicated minimum/guaranteed scale found. Two UDP game ports 16261/16262, optional TCP 27015 Source RCON. 32 default players, range up to 254 but source warns above 32. Current and [B41 publisher API](https://projectzomboid.com/modding41/zombie/network/ServerOptions.html) confirm schema changes; current API not version-pinned.
- [Sandbox reference](https://pindrop.gg/project-zomboid/sandbox-settings), [pinned survey CSV](https://github.com/Zackpaul15/Project-Zomboid-Systems/blob/97b00df12ae718bef7af279c4119ba864f62d1d5/modding/data/sandbox-options.csv) 269 settings including nested types and constructor vs preset defaults. Current count agrees, exact current schema equivalence unverified. [September B42 command registry](https://wiki.supercraft.host/wiki/project-zomboid/console_commands/) 78 command entries / 92 names, [roles guide](https://projectzom.com/admin-guide.html) and [42.21 role conflict](https://pzfans.com/admin_panel_mia_quick_fixes_for_zomboid_b4142_powers/). Role capabilities vs old fixed roles; console and RCON vs authenticated in-game commands. [Backup layout](https://vainasher.github.io/project-zomboid-kb/admins/admins-backups-migration/) and [corroborating backup guide](https://wiki.supercraft.host/wiki/project-zomboid/backup_player_data/): account DB, world/players/vehicles, configuration, mods and local-client state separate. 
- [Versioned configuration and operating-interface catalogue](PROJECT-ZOMBOID-CONFIGURATION-CATALOGUE.md) records complete secondary INI enumeration, 269 pinned data-survey rows, flags, command names/capability leads, [optional wrapper pinned 5f9d6fc2](https://github.com/SixFourSeven-2077/pzserver-docker/tree/5f9d6fc2a6abc5f437cf321da02eec521b26a193) directly inspected 422 env keys, 144 INI and 270 Lua substitutions, 4 scripts; wrapper predates present release. [Current mod storage announcement](https://projectzomboid.com/blog/news/2026/12/build-42-23-released/) and [mod policy](https://projectzomboid.com/blog/modding-policy/), [Java mod advisory](https://projectzomboid.com/blog/news/2026/10/a-note-on-java-mods-and-modding/). Source conflicts, no-tooltip values, current role list/enum labels, exact native backup and transfer behavior remain explicit gaps. No official container identified or optional tooling selected.

## Grouped requirements

**112 candidate groups — 18 common, 24 optional/conditional, 70 Project Zomboid-specific.** Preliminary classifications until all 20-family inventories are compared. Evidence row counts do not add to candidate groups.

### Common requirements

| ID | Candidate group | Requirements and boundaries |
|---|---|---|
| PZ-C01 | Authorized acquisition | Server app independent from owned client; user acquires separately; preserve entitlements, external storage, no game assets/private data in Git. |
| PZ-C02 | Install/update distinction | Resume/retry, validated package, cache, scratch space, partial failures; install/repair/download not equivalent to start; update separately authorized. |
| PZ-C03 | Host/runtime compatibility | Linux/Windows operator requirement independent of actual Java/native host and optional container; verify OS/arch/runtime before allocation. |
| PZ-C04 | Instance identities | Deployment ID, package, internal server name, public name, state root and endpoints separate; prevent cross-instance collision. |
| PZ-C05 | Config provenance | Defaults, generated files, overrides, presets, launch flags, UI changes and runtime state separate; preserve effective value evidence. |
| PZ-C06 | Typed edits | INI/Lua nested types, exact key casing, lists, enum/version/units/sentinels, unknown data and atomic edits; never execute untrusted config. |
| PZ-C07 | Secrets | Join/admin/RCON/account/Discord secret classes; redaction and restricted storage/backup; avoid argv leaks and plaintext transport. |
| PZ-C08 | Network planning | Bind, transport, ports, NAT/CGNAT, UPnP, DNS and listing/privacy separate; explicit authorization of changes. |
| PZ-C09 | Readiness | Process existence, socket, correct world, required mods, account authentication/client join and playable service are separate gates. |
| PZ-C10 | Graceful shutdown | Warn, save, quit, check exit and durable evidence; emergency stop separately authorized; unknown response not success. |
| PZ-C11 | Supervision | Distinguish user stop, crash, pending maintenance, recovery; bounded retries and no unauthorized restart/update. |
| PZ-C12 | Telemetry | Host resources vs engine statistics, logs, occupancy, latency/save durations and unavailable status; retention and privacy. |
| PZ-C13 | Persistence boundary | Game and mod binaries, account and world data, configuration, external integrations, logs and player-owned state distinct. |
| PZ-C14 | Backup | Consistent manifest, schedule, destinations, hashes, retention and protected recovery copies; native rotation not sufficient. |
| PZ-C15 | Restore | Restore staged full matching version and identity, verify login/world/character state, hold original and current copies. |
| PZ-C16 | Maintenance | Warn and drain, preserve coherent backup, patch with intended release, validate first start and post-change compatibility/rollback. |
| PZ-C17 | Authority and audit | Read/administration/gameplay mutation/host/destructive permissions separate; target, intent, result and unknown state preserved. |
| PZ-C18 | Cross-game design gate | Owner single-active-game preference vs independent multi-instance operators; no PSMS architecture or generalization selected. |

### Optional or conditional requirements

| ID | Candidate group | Requirements and boundaries |
|---|---|---|
| PZ-O01 | Windows native launch | Steam Tools or SteamCMD, bat launcher and service identity, bundled runtime and firewall; exact x64/32-bit compatibility test. |
| PZ-O02 | Linux native launch | SteamCMD, start-server.sh and ProjectZomboid64.json, separate permissions/runtime and disk/filesystem constraints. |
| PZ-O03 | macOS candidate host | Steam depot and community script lead; verify actual launcher, runtime, architecture, not a chosen PSMS host. |
| PZ-O04 | Steam vs no-Steam | Match client transport and entitlement; -nosteam separate profile, possible GOG client compatibility to test; no auth bypass. |
| PZ-O05 | Hosted co-op vs dedicated | Client Host-session profile differs from persistent dedicated, passwords/account limits ignored or different in co-op; no assumption all files migrate. |
| PZ-O06 | Pre-release profile | Branch and build ID, opt-in and client/mod match, separate state/test instance; stable version label alone insufficient. |
| PZ-O07 | Legacy profile | B41 historical and temporary restricted client access, unknown server availability; unsupported security risk and separate save; no automatic downgrade. |
| PZ-O08 | Remote console | Source RCON optional TCP, private access and password, encoding/framing/timeout; no public HTTP API assumed. |
| PZ-O09 | In-game administration | Admin GUI and slash commands with native roles; actor-dependent help; do not equate with console/RCON. |
| PZ-O10 | Server console | Local stdin command surface and bootstrap prompts; protect high authority and parse replies reliably. |
| PZ-O11 | Optional LinuxGSM | Separate installer/supervisor operations and OS/dependency constraints; source and shutdown must be tested, not adopted. |
| PZ-O12 | Optional container | Community wrapper, build-time acquisition, tags/digest, external data volume, image redistribution/licensing review. |
| PZ-O13 | Container init | First-run envsubst generation vs existing user config; prevent volume deletion to apply changes, template escaping and ownership. |
| PZ-O14 | Container resource controls | JVM heap JSON edits plus container limits, PUID/PGID, non-root process; no assumption host memory equals max heap. |
| PZ-O15 | Container process management | Tini, TERM trap, RCON save/quit, fallback TERM, stop grace period and process-only healthcheck; uncertain save outcome. |
| PZ-O16 | Container maintenance scripts | Notice delays, fixed volume, seven-day pruning, start-if-down can defeat intentional stops; verify consistency, lock and authority. |
| PZ-O17 | Workshop extension acquisition | Numeric app/item IDs, source rights, cache location, manifest/version/disk, independent from enabled list. |
| PZ-O18 | Local mods | Local authorized Lua/script/maps, permissions, correct version folders, client match, risk of unavailable dependencies. |
| PZ-O19 | Discord integration | Optional token, chat/log/command channels, separate egress consent, native command authority and leakage safeguards. |
| PZ-O20 | Webhook integration | Slack-compatible address setting; opt-in outbound data and secrets; availability/current semantics unverified. |
| PZ-O21 | Voice | Enable and range/3D controls, voice moderation, network and privacy; client behavior verified separately. |
| PZ-O22 | UPnP | Optional router changes, route/port mapping verification; never enable as hidden side effect. |
| PZ-O23 | Modded restore | Versioned map and content, mod-specific persistent data, original and staged manifests, compatibility test. |
| PZ-O24 | Custom world/spawn scripts | Operator-provided Lua config and spawn data, generated/persisted effects, injection avoidance and rights review. |

### Project Zomboid-specific requirements

| ID | Candidate group | Requirements and boundaries |
|---|---|---|
| PZ-E01 | Server app/client separation | Steam dedicated 380870 vs game 108600; exact depot/platform identity, no game entitlement implied. |
| PZ-E02 | Current public/pre-release builds | 42.23 stable 27379959 vs 27293642 pre-release; same game label but different manifest identity, reject unverified pair. |
| PZ-E03 | B41 retirement | Public legacy41 removed; publisher temporary legacy41backup client only, earlier B42 backups removed, 42.22 backup unavailable for security reasons. |
| PZ-E04 | Incompatible save versions | B41 cannot load in B42, 42.22 unmodded forward-load tested by publisher; no guarantee on modded worlds or reverse migration. |
| PZ-E05 | Startup memory flags | Windows 16g initial/max vs Linux 8g cap shipped, not minimum; Java nonheap/native overhead, OS reserve, exploration and players measured. |
| PZ-E06 | Profile and root |  -servername selects internal configuration and save/database; -cachedir= data root; public name independent; prevent unintended newly generated world. |
| PZ-E07 | Bootstrap credentials | Interactive first administrator password prompt or username/password flags; detect prompt/timeout, protect argv, do not rotate silently. |
| PZ-E08 | Five config file leads | INI, SandboxVars.lua, spawnpoints.lua, spawnregions.lua, zombies.ini code reference; generated versus optional files distinguished. |
| PZ-E09 | INI schema | 145 observed 42.23 field leads; 23 no tooltip, truncated/masked values; explicit current-vs-historical validation. |
| PZ-E10 | Sandbox schema | 269 pinned typed paths, nested tables, enum indices, constructor vs preset vs effective defaults; exact current values to verify. |
| PZ-E11 | Preset handling | Apocalypse/Rising/Outbreak/Extinction/Six Months Later, exact profile availability; preset application not equivalent to live world editing. |
| PZ-E12 | Spawn coordinates | SpawnPoint tuple 0,0,0 sentinel, coordinate range and world/map identity; spawn items use comma delimiters. |
| PZ-E13 | Spawn regions | Separate Lua spawn region and point scripts, custom maps and generation; existing characters not respawned automatically. |
| PZ-E14 | Game endpoint pair | DefaultPort and UDPPort 16261/16262 UDP, separately assigned for concurrent instances; historical extra ports not assumed current. |
| PZ-E15 | RCON endpoint | RCONPort default 27015 TCP with distinct password; actual binding and credential rotation restart requirements to test. |
| PZ-E16 | Public listing | Public, PublicName, PublicDescription, announced IP; Steam listing may still appear when Public=false, no privacy promise. |
| PZ-E17 | Join policy | Open, Password, whitelist, SteamID allow lists, account/password registration, MaxAccountsPerUser; co-op exceptions. |
| PZ-E18 | Population limits | MaxPlayers 32 default, 1–254 source bounds, >32 risk and admins excluded; no artificial capacity guarantee. |
| PZ-E19 | Connection policy | PingLimit sentinel 0, queue enabled/timeout, DenyLoginOnOverloadedServer; not substitute for host/resource preflight. |
| PZ-E20 | Packet and streaming rate | MaxPacketsPerSecond added 42.23 (300 default, 100–1000 reported); streaming/desync and anti-cheat mode distinct. |
| PZ-E21 | Role model | B41 fixed access levels vs B42 configurable role/capability bundles, custom roles and actor-dependent admin UI. |
| PZ-E22 | Role identity conflict | Lowercase built-in role leads, stale overseer help vs rejection; enumerate real current roles and gate grants by target. |
| PZ-E23 | Account administration | adduser/setpassword and SteamID operations; protect per-user credentials and avoid leaking passwords into logs. |
| PZ-E24 | Whitelist operations | Add/remove user and all online users, open vs closed enrollment; death-triggered removal independent; no bulk approval implicit. |
| PZ-E25 | Moderation | Kick, ban username/SteamID/IP, unban, voiceban and reason; separate identity matches and sanction scope. |
| PZ-E26 | Operator roles and admin grants | grantadmin/removeadmin/setaccesslevel; protect last admin, audit privilege change, do not rely on host role alone. |
| PZ-E27 | Command catalogue | 78 command entries/92 names in pinned earlier B42 registry; live help and aliases, stale help, list collision and no unsupported command synthesis. |
| PZ-E28 | Roster and diagnostics | players/connections vs stats and log controls; output/logs may contain sensitive account/network data. |
| PZ-E29 | Live INI edits | showoptions/changeoption/reloadoptions; active vs file values and restart-dependent changes verified per key; filter secrets. |
| PZ-E30 | Graceful save | save and quit commands, periodic loaded map save versus whole-state consistency, asynchronous completion markers and failure detection. |
| PZ-E31 | World generation command | worldgen start/recheck/stop/status leads, generation progress and destructive changes separated. |
| PZ-E32 | Seed and map identity | Seed run-time value, map_worldgen.bin, map selection and existing generation; deletion not ordinary setting change. |
| PZ-E33 | Reset identity | ResetID/ServerPlayerID linked character identity, soft reset may require new chars; preserve actual generated values, tooltip polarity unresolved. |
| PZ-E34 | Native backups | Count/start/version/period settings; native first-load automatic save backup does not guarantee full account/mod coverage. |
| PZ-E35 | Map persistence | Full Saves/Multiplayer/<name> chunk trees, time/meta, map_sand and nested files; not partial copy or assumed layout across builds. |
| PZ-E36 | Character persistence | players.db server-owned character progress, death/new character, inventory and identity; preserve DB sidecars in stopped snapshot. |
| PZ-E37 | Vehicle persistence | vehicles.db separate from player DB, changed map chunks and linked vehicle inventory may be interdependent. |
| PZ-E38 | Account persistence | db/<name>.db access/whitelist/bans/roles distinct from players.db; sensitive backup and restore; schema unverified. |
| PZ-E39 | Player-owned client state | Client map exploration/connection cache may reside outside server; co-op map_visited_server lead, profile rename may strand local state. |
| PZ-E40 | Save/world migration | Co-op vs dedicated and standalone world conversion separate; profile name/world identity and account mapping; never assume character import. |
| PZ-E41 | Mods vs Workshop items | Numeric item list vs internal mod ID list; one package multiple mods; current backslash syntax conflict and historical format change. |
| PZ-E42 | Mod dependencies | mod.info id/require, framework order, B42 version/common dirs, Workshop availability and transitive dependencies. |
| PZ-E43 | Custom map order | Map folder names semicolon-separated (base name includes comma), map mods before base; explored chunks not retroactively regenerated. |
| PZ-E44 | Mod startup updates | Downloaded vs enabled vs loaded/checksum verified; Workshop update on start triggers maintenance; no automatic restart authority. |
| PZ-E45 | Mod update detection | checkmodsneedupdate sends result to logs; compare source revisions and permission; not proof of safe apply. |
| PZ-E46 | Mod storage isolation | 42.23 getModStorage per-ID dirs, valid filename ID constraints; invalid ID warning and storage disabled, not mod disabled. |
| PZ-E47 | Mod ID migration | renamedFromId fallback; preserve old/new paths, handle collisions/case and restore both, verify any automatic migration. |
| PZ-E48 | Unsupported Java mods | Publisher warns internal Java interface unsupported and update-prone; isolate extension risk and require review. |
| PZ-E49 | Lua hot reload | reloadlua/reloadalllua re-exec code, not a benign settings operation; separate control and test, no arbitrary setlua. |
| PZ-E50 | PvP and safety | PVP and per-player SafetySystem, toggle/cooldown/disconnect delay, PvP logging, damage multipliers; dependencies and actor consent. |
| PZ-E51 | Safehouse policies | Admin/player claims, survival duration, trespass/loot/fire, respawn, inactivity release, non-residential and disguises. |
| PZ-E52 | Safehouse mutations | addtosafehouse/kickfromsafehouse/releasesafehouse, ownership and map area, destructive release distinct. |
| PZ-E53 | Factions and war | Faction creation/tag requirements, war start delay/duration, safehouse hit points; conditional settings preserve interactions. |
| PZ-E54 | Respawn and death | Death announcements, whitelist drop, respawn with self/other and safehouse, death/character continuity distinct. |
| PZ-E55 | Chat and filtering | GlobalChat, streams, welcome/name visibility, character limit and slow mode, bad/good word files and policy enum conflict. |
| PZ-E56 | Radio visibility | Staff-specific and invisible-player radio toggles, scoreboard/name/coordinates and map remote-player visibility; privacy and role changes. |
| PZ-E57 | World simulation pause | PauseEmpty, sleep allowed/needed, fast-forward, animal-specific behavior; online status vs simulation running. |
| PZ-E58 | Zombie distribution and lore | Population, migration, respawn, senses, infection, fake death, damage, crowd effects; nested config and generated vs current state. |
| PZ-E59 | Time, weather and utilities | Day/year/cycles, shutoff modifiers, meta-events, rain/storm, world rules vs live intervention. |
| PZ-E60 | Loot and respawn | Numeric per-category loot and rarity, respawn keys moved INI to sandbox, construction and safehouse interactions, generated world impacts. |
| PZ-E61 | Survival and progression | Health, injuries, nutrition, food decay, traits, per-skill XP and reading; constructor vs preset vs per-player mutations. |
| PZ-E62 | Vehicles and fuel | Spawn/rates/condition, towing restrictions, attraction and fuel, engine effects; separate persistence and sandbox rules. |
| PZ-E63 | Animals and farming | Animal lifecycle, stats/mating, ranch/tracks, rats/grass, crops/nature/climate; simulation scale and version differences. |
| PZ-E64 | Firearms and world cleanup | Gameplay sandbox controls, corpse/blood/item deletion, trash, fire spread, container limits; destructive cleanup and irreversible changes. |
| PZ-E65 | World/GM mutations | Weather/event/horde/entity removal, teleport, god/invisibility/noclip, items/keys/XP/vehicles; target/authority explicit. |
| PZ-E66 | Anti-cheat versioning | B41 24 boolean protection fields and thresholds vs B42 named enum modes (11 December leads); no ordinal migration or weakening. |
| PZ-E67 | Logging and evidence | PvP, perk, command/action filters and stats period; timestamped logs and support bundle contain sensitive config/state; redact. |
| PZ-E68 | Client compatibility acceptance | Matching build/backend/Workshop revisions/Lua checksum; authenticated join, actual world and character test; listing and sockets insufficient. |
| PZ-E69 | Version rollback limits | Unavailable branch, old package, stale mod and incompatible save are distinct; retain authorized source version where allowed, never rollback by assumption. |
| PZ-E70 | Mod and asset licensing | Publisher mod policy, author permissions, private packs not for redistribution, proprietary client/server data outside Git; no wrapper/image license approval. |

## Operational documentary acceptance and validation boundaries

1. Package and branch identity: obtain only authorized native depot using external user-owned cache; verify distribution, actual build ID, launcher/runtime, generated configuration and required permissions; account bootstrap without leaking credentials. Keep binaries and clients out of Git. No auto-switch unstable/legacy or implicit downgrade; verify client version and backend individually.
2. Configuration: create and test isolated named deployment and data root, preserve all unknown INI and nested Lua keys, enum meanings, no-tooltip and conflicting constraints; check persisted/effective values and native reload behavior. New seed, profile rename, soft reset, worldgen, mod/map changes and role edits have distinct approvals; do not silently recreate state.
3. Network/readiness: test UDP pair, NAT/listing and whitelist separately, administrative RCON only private; verify Steam vs non-Steam, correct loaded world, public listing independence from access, authenticated client join and play with matching mods. Verify capacity by actual simulation/world size, player count, native and JVM memory, disk and network; don't claim 254-player support from input bounds.
4. Persistence and recovery: select service account and stable server name, prove state locations. Capture stopped world tree, character/vehicle DBs plus sidecars, account/access DB, complete matching config/spawn scripts, IDs, mod manifests and mod storage, independent backups and hashes. Native first-load/version backups and periodic saves alone do not prove recoverability. Restore staged with exact compatible release; verify existing player/account/characters, world chunks, vehicles, safehouses, mods and local-client state limitations. Preserve source and current data; no B41-to-B42 conversion promise. 
5. Administrative control: test current help/capabilities, admin bootstrap, restricted least privilege, console vs RCON vs GUI command outcomes, warning/save/quit and observed durable state, interrupted/failing states, no unintended restart. Game-state mutation, mod updates, database/account edits, destructive world resets and host process authority kept separate.
6. Optional profiles: verify exact wrapper source/version/licenses, first-run template precedence, failure modes, container stop grace, backup restore and lifecycle ownership. LinuxGSM, Mac/older launcher, unsupported Java, GOG/no-Steam client and temporary legacy availability require separate verification. Never treat wrapper features as native.

## Explicit gaps, not deployment certification

No executable or game/client assets acquired or run in this discovery. No full current release primary INI/sandbox schema or command registry from an acquired depot; direct secondary extraction and pinned survey differ in date. Per-option current enum labels, defaults, persistence and restart semantics (including anti-cheat modes, chat filtering conflict and packet controls), exact 42.23 role/capability set and alias behavior, file generation, DB schema and backup implementation, ModStorage exact path/fallback and client-local state, current macOS native launch and no-Steam/GOG compatibility, legacy dedicated branch availability, current CPU/RAM capacity, firewall/UPnP and real network connectivity are runtime validation items, not unsupported promises. Proprietary game content, mods, credentials and player data may not be added to PSMS Git. No architecture, common adapter, permission model, deployment plan or wrapper adoption selected. Next independent discovery: Left 4 Dead 2.
