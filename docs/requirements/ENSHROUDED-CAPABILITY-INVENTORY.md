# Enshrouded — independent capability inventory

**Date:** 2026-12-17  
**Status:** documentary discovery complete for the selected family; no integration, deployment, runtime certification, game acquisition or architecture authorized. PC native Windows dedicated server is the investigated package; PS5 and legacy/current save/build profiles are subprofiles, not new game-family/edition targets.

## Primary evidence, compatibility and capacity

- Publisher [installation](https://enshrouded.zendesk.com/hc/en-us/articles/16051370691485-Dedicated-Server-Installation-on-Steam), [dedicated server FAQ](https://enshrouded.zendesk.com/hc/en-us/articles/16056312924957-Dedicated-Server-FAQ), [host settings](https://enshrouded.zendesk.com/hc/en-us/articles/16055441447709-Dedicated-Server-Configuration), [role settings](https://enshrouded.zendesk.com/hc/en-us/articles/19191581489309-Server-Roles-Configuration), [gameplay settings](https://enshrouded.zendesk.com/hc/en-us/articles/20453241249821-Server-Gameplay-Settings), [recommended dedicated specifications](https://enshrouded.zendesk.com/hc/en-us/articles/16055628734109-Recommended-Server-Specifications). The published host/gameplay references predate 1.0; the official setup describes native Windows executable, not a native Linux binary. Official dedicated server in Steam Tools; SteamDB marks the standalone tool free-to-download; community source confirms anonymous SteamCMD and forced Windows download for Wine/Proton. Separate game client acquisition and platform entitlement.
- Public release 1.0 October 15, 2026, [publisher change notes](https://enshrouded.com/en-US/news/release-trailer-changelog-everything-you-need-to-wait-for-tomorrow), [news index for patch series](https://enshrouded.com/en-US/news); current observed Dec15 hotfix 1.0.2.5, internal version 1326332. [Dec1 1.0.2.0](https://enshrouded.com/en-US/news/changelog-for-patch-2) changes fishing from world setting to per-player and adds Adventure Sharing; Dec1 hotfix 1.0.2.2 client only (no server update); subsequent builds address 16-player crashes and character-save issues. Validate exact installed client-server compatibility; patch, internal version and Steam BuildID are distinct.
- [SteamDB dedicated app 2278520 depots](https://steamdb.info/app/2278520/depots/) public build 27410843, Dec15. Windows x64 depot 2278521 approximately **7.50 GiB installed / 3.36 GiB compressed download**. Windows-filtered totals include redist, **7.56 GiB / 3.38 GiB**; unfiltered total 7.66/3.41 does not establish native Linux package. VC++ shared redist metadata not fully sized. Client app 1203620 separate. Additional runtime/prefix, temporary patch/cache, world, logs, backup overhead not included. Historical 13 GB installation guidance and current 30 GB free disk recommendation are not metadata-measured size.
- Publisher historical 2024 resource guidance: 4–6 players i7 ~3.2GHz 6 cores/12 threads; 16 players ~3.7GHz 8 cores/16 threads; 16 GB RAM, SSD 30 GB free, up to roughly 100 MB per world, network 2 Mbit/s upload/player with corresponding download capacity. Older FAQ estimates ~4.4 GB idle RAM +100 MB/player, ~6 GB at full capacity and five-minute saves. Current 1.0 workload not benchmarked; no host assignment or personal hardware qualification. Estimate capacity independently of installation size; one active deployment per owner's preference.
- [Publisher FAQ](https://enshrouded.com/en-US/FAQ), [support FAQ updated Dec 10](https://enshrouded.zendesk.com/hc/en-us/articles/9223654187805-Frequently-Asked-Questions): PC up to 16, PS5 up to 8, separate entitlements, no PC/PS5 cross-platform play at launch and no committed timing; Xbox planned Q2 2027, no PS3 profile. Do not assert PC dedicated binary hosts PS5 or console-native dedicated packages. Client characters carry their equipment, skills and personal discoveries between worlds; world-bound NPCs/stations and shared discoveries do not transfer with them.
- [Publisher Save Game Management, Dec10](https://enshrouded.zendesk.com/hc/en-us/articles/17764283835677-Save-Game-Management): 1.0 named world and character saves, ten age-tier world backups, account-specific global.ksd, local vs Steam Cloud. Launch FAQ confirms conversion to new format; older hash/index-era wrapper treats format differently; rollback must be version-aware. The native close-world operation flushes the main world; dedicated shutdown evidence still required.
- [Configuration catalogue](ENSHROUDED-CONFIGURATION-CATALOGUE.md) records 14 host paths, 37 current named gameplay keys, 1 removed historical key, 1 unresolved world setting (updraft), 8 role fields, and pinned optional wrapper environment, roles, settings and lifecycle operations. Community 1.0.2 readme/data source conflicts retained. Pinned wrapper source [93b8c7f](https://github.com/mornedhels/enshrouded-server/tree/93b8c7faa7559ff4a99d826a0c0fc1f31ca2a960); optional extension leads and evidence in catalogue. Native admin surfaces are configuration, in-game group permissions/moderation, logs/process and discovery/query; no documented native RCON/admin API. Do not conflate optional wrapper/extension features with stock server behavior.

## Grouped requirements

**89 candidate groups — 18 common, 25 optional/conditional, 46 Enshrouded-specific.** Candidate classifications only, prior to full comparative review. Catalogue counts are separate evidence counts rather than added capability groups.

### Common requirements

| ID | Candidate group | Requirements and boundaries |
|---|---|---|
| EN-C01 | Authorized acquisition | Separate official server package, user-owned client, installation cache and licensing. No binaries/assets/private data in Git; provenance, integrity and owner consent. |
| EN-C02 | Install lifecycle | Acquire/resume/retry, repair/validate, update vs launch; verify dependencies, space and bandwidth; no implicit update or reinstall. |
| EN-C03 | Host compatibility | Native host OS/runtime separate from operator OS; Windows x64, optional Linux compatibility with independent validation. |
| EN-C04 | Instance identity | Logical deployment, executable, configuration, advertised name, world root, version, role identity and endpoints independently identified. |
| EN-C05 | Configuration sources | Separate native generated defaults, preset, explicit file, optional wrapper env and effective runtime, detect drift and preserve unknown fields. |
| EN-C06 | Typed edits | JSON schema/type/enum/range and dependency validation, unknown values preserved; atomic offline modification; invalid JSON diagnostic, not delete/recreate. |
| EN-C07 | Secret handling | Per-role join secrets, operator and external accounts; redact logs/config/backups/env, rotate explicitly; no secrets in Git. |
| EN-C08 | Endpoint planning | Bind IP, query and actual gameplay transport, firewall/NAT/router and backend connectivity; check collisions and visibility independently. |
| EN-C09 | Lifecycle proof | Distinguish acquisition, dependency readiness, process alive, world loaded, host online, listing and real client joining/progression. |
| EN-C10 | Graceful stop/restart | Warn players, use tested shutdown, wait for saved-state proof and exit; separate forced termination from successful stop. |
| EN-C11 | Supervision | Intentional stop distinct from crash; bounded retrials, explicit schedule/maintenance windows; supervisor and update policies must not fight. |
| EN-C12 | Monitoring | CPU/RAM/disk/network, process, world readiness, player counts, log/archive failures and save duration; label source and confidence. |
| EN-C13 | Storage boundaries | Instance binary, generated config, world/character boundaries, logs, crash dumps, mod state, runtime and separate backups; measure actual overhead. |
| EN-C14 | Backup authorization | Select scope and version, quiesce or prove consistency, checksum archives, verify free space and permissions, separately approve retirement. |
| EN-C15 | Recovery workflow | Preserve original, choose backup/loss window, verify compatible build and save identity, restore isolated and validate client/gameplay. |
| EN-C16 | Maintenance gates | Separate checking/downloading, stopping, changing files and relaunch; preflight, snapshot, compatibility review, failure recovery, no automatic acceptance. |
| EN-C17 | Administrative authority | Read vs mutate, player moderation vs server administration vs world-destructive change, identity, authorization, result and audit; don't imply RCON. |
| EN-C18 | Portability and scope | Linux and Windows PSMS, owner one-active-game preference vs multi-instance operators, no host/runtime/architecture chosen. |

### Optional or conditional requirements

| ID | Candidate group | Requirements and boundaries |
|---|---|---|
| EN-O01 | Official PC distribution | Steam Tools or app 2278520, separate PC game 1203620; SteamCMD anonymous proved in optional wrapper code, not installation test. |
| EN-O02 | Native Windows dependencies | Executable beside generated config, x64 Windows/VC++ redistributables; service/console account and actual prerequisites verify. |
| EN-O03 | Linux Wine compatibility | Forced Windows SteamCMD content then Wine prefix, no native Linux server evidence; compatibility runtime, dependencies and overhead separate. |
| EN-O04 | Linux Proton compatibility | Proton runinprefix, Steam compat data paths, Wine prefix and process tree; separate compatibility and version tests. |
| EN-O05 | Container packaging | Optional pinned wrapper source profile; isolate data mount/users/network, verify image digest, license and dependency versions; not native publisher release. |
| EN-O06 | Wrapper supervisor | Root supervisor, lower privilege game UID/GID, Unix socket and eight programs including cron; control boundary and policy conflicts. |
| EN-O07 | Wrapper override mapping | ENV host/role/preset keys vs native file; preserve omitted keys, validate tags, wrapper-created groups not native presets; beware env secrets. |
| EN-O08 | Wrapper Steam updater | Branch/build checks and manifest parsing, unknown target accepted with warning, retry removes steamapps path; no rollback guarantee. |
| EN-O09 | Wrapper cron update policy | UPDATE_CRON and UPDATE_CHECK_PLAYERS false default; when enabled unknown/non-empty status blocks update; operator consent separate. |
| EN-O10 | Wrapper restart policy | Restart scheduling/player check/pre-post hooks; offline state and restart intent separate; avoid accidental startup. |
| EN-O11 | Wrapper backup implementation | ZIP current world*.ksd vs legacy index/archive; excludes other state; count retention zero unlimited; live consistency unresolved. |
| EN-O12 | Wrapper hooks | Seven shell hooks around bootstrap, backup, update, restart; execute code under service identity; consent, redaction and auditing. |
| EN-O13 | Wrapper shutdown | INT then TERM/KILL timeout escalation; process matching and 90s supervisor timeout; verify scoped cleanup and durable state. |
| EN-O14 | Wrapper role reset | Privileged reset-roles operation, configuration ownership and moderation consequences; not native administrative API. |
| EN-O15 | Steam discovery | PC browser, Steam favorite IP/query port, server list filters; query endpoint not proof of actual transport or end-user reachability. |
| EN-O16 | A2S observation | Community wrapper uses A2S player queries; INFO candidate, player roster completeness and RULES unresolved; never write via status query. |
| EN-O17 | Public reachability | IPv4 bind, router/firewall and NAT/CGNAT/backend; public listing vs actual join. No universal port-forward recipe or admission assumption. |
| EN-O18 | Local/peer hosting | Player-hosted session vs always-on dedicated server; peer process, hosting permission and save/character state model distinct. |
| EN-O19 | Console platform consideration | PS5 client 8-player sessions, separate entitlement and no documented cross-platform support; Windows PC server does not prove PS5 join; PS3 unsupported. |
| EN-O20 | Steam Cloud ownership | Player remote saves under account directory, sync conflicts; explicit consent before transfer/disable/select local. Not dedicated host's normal world persistence. |
| EN-O21 | Adventure Sharing | 1.0.2.0 shares importable world saves via external feature; reupload permission and creator account rights; not equivalent to arbitrary self-hosted import or distribution. |
| EN-O22 | Community EML | Pinned v0.2.0 unofficial mod loader, proxy DLL and mods folder; version dependency, server/client scope and save impact. |
| EN-O23 | Community Enshwick | Alpha framework for game/server mods, Rust/Luau/C/C++/data packs; versioned API not native admin SDK. |
| EN-O24 | Community shroudlink | Separate server extension and optional client add-on, game build data and mod hot reload claims; test actual compatibility and trust. |
| EN-O25 | Third-party code governance | DLL/script hooks, integrity/license, privilege and compatibility, extension disable and rollback, separate mod and game update; no default installation. |

### Enshrouded-specific requirements

| ID | Candidate group | Requirements and boundaries |
|---|---|---|
| EN-E01 | Server version identity | Public Steam BuildID 27410843, 1.0.2.5 internal 1326332 (Dec15), package version vs player version; preserve pinned builds, not interchange identifiers. |
| EN-E02 | Patch-target differences | 1.0.2.2 client-only hotfix; later character-save and multiplayer crash fixes. Do not require numeric equality blindly or expose unsupported older branches. |
| EN-E03 | Package size | 7.50 GiB server depot installed / 3.36 GiB compressed; Windows filtered incl redist 7.56/3.38 GiB; not full client or runtime footprint. |
| EN-E04 | Resource guidance | Historical official 4–6: i7 3.2GHz 6c/12t, 16 max: 3.7GHz 8c/16t; 16GB RAM, SSD 30GB free. Test 1.0 workload, not assign owner's machine. |
| EN-E05 | Memory and world sizing | Older FAQ estimates ~4.4GB idle +100MB/player, ~6GB full; older world sizes 1–100MB, disk recommendations not current exact consumption. |
| EN-E06 | Connection bandwidth | Official historical 2 Mbit/s upload per player matching download; 4–6 players ~8–12, 16 ~32 Mbps each way; real peak/jitter tested later. |
| EN-E07 | Generated host JSON | enshrouded_server.json next to executable; missing config freshly generated; existing may update/migrate; preserve pre-change and no blind regeneration. |
| EN-E08 | Advertised server name | name and tags; public display, tag array and exact allowed values; distinguish server label from deployment identity. |
| EN-E09 | Save root | saveDirectory default ./savegame, absolute/relative path resolution and instance isolation, preserve world identity. |
| EN-E10 | Log root and rotation | logDirectory ./logs, archived logs/backup; crash dumps beside exe, log fan-out/retention and access. |
| EN-E11 | Bind and query | ip 0.0.0.0 and queryPort 15637; IPv4; legacy gamePort 15636 vs current absent. Verify protocol/backend routes before exposing ports. |
| EN-E12 | Slot limit | PC 1–16 configured cap, distinct from PS5 8, player load guidance and reserved slots in same capacity. |
| EN-E13 | Voice/chat | Proximity/Global voice mode, separate enableVoiceChat and enableTextChat (false defaults); moderation/privacy and actual state. |
| EN-E14 | Difficulty policy | Default/Relaxed/Hard/Survival/Custom; explicit gameSettings apply in Custom only; preserve inactive custom values and inspect preset effective behavior. |
| EN-E15 | Player-vitality ratios | Health, mana, stamina 0.25–4; factor unit differs from UI percentages. |
| EN-E16 | Environment survival | Cold/body heat, diving oxygen, Shroud duration/timing; diving range conflict between packaged-readme report and game data. |
| EN-E17 | Equipment and food | Durability, starvation enablement, food buff duration, nanosecond hunger timing; controls dependent on starvation choice. |
| EN-E18 | Death drops | Tombstone policy three values; progression and inventory effects, no automatic player item restoration. |
| EN-E19 | Weather and movement | Glider turbulence and weather; 1.0 updraft charge duration documented, native key/range unresolved. |
| EN-E20 | Gathering and production | Mining damage, plant growth, resource stack amount, factory production; typed ratios, versioned effective impact. |
| EN-E21 | Upgrade economy | Perk upgrade recycling fraction and cost factor; official prose/sample mismatch, preserve current observed default. |
| EN-E22 | Experience channels | Combat, mining, exploration/quests; mining can be zero; independent factors and impact. |
| EN-E23 | Encounter population | Fixed spawn amount vs Automatic scales to nearby active party, not full session; aggro pool independent. |
| EN-E24 | Enemy balance | Enemy damage/health/stamina/perception; boss damage/health separate; source range conflicts retained, no silent clipping. |
| EN-E25 | Threat and pacification | Threat ratio and pacify-all-enemies flag; no assumed equivalent of PvP or spectator controls. |
| EN-E26 | Taming preferences | Keep/LoseSome/LoseAllProgress on startle. |
| EN-E27 | Time cycle | Day/night independently expressed integer nanoseconds; 2–60 min; ensure exact conversion. |
| EN-E28 | Curse severity | Easy/Normal/Hard; version-specific curse effects. |
| EN-E29 | Flame threshold | flameLevelFogRemoval added in 1.0; readme 0–20 vs game data 1–11, default 11 lead, actual build verify. |
| EN-E30 | Fishing moved to player | Historical fishingDifficulty world setting removed from world in 1.0.2.0; player setting now, no automatic server override. |
| EN-E31 | Role-based join | userGroups separate password per role; generated random credentials; top-level password superseded; blank/duplicate/precedence test. |
| EN-E32 | Role customization | Admin/Friend/Guest/Visitor example roles (Helper historical label); role name not permissions; four independent access tiers customizable. |
| EN-E33 | Permission granularity | Kick/ban, access inventories, edit world, edit base, extend base five booleans; explicit group fields and authority, verify actual actions. |
| EN-E34 | Reserved slots | Per-group reservation counted within capacity; summed constraints, full-list behavior, reserved seat join and default zero. |
| EN-E35 | Dedicated vs hosted authority | Dedicated server does not support live promotion/demotion; 1.0 player-hosted one password then persistent per-character promotion/demotion. |
| EN-E36 | Moderation state | In-game kick/ban privileges plus bannedAccounts array, exact element structure, unban, identity and persistence unresolved. No native allowlist claim. |
| EN-E37 | Read-only console and logs | Older HostOnline/Lobby Host_Online and deserialize events; log timestamps and host readiness not proof of network/client join. No stock command input or RCON verified. |
| EN-E38 | World vs character ownership | World contains bases, NPCs, unlocked stations/recipes and world shared progression; player-owned transferable character equipment, inventory, skills and personal discoveries; separate backup scope. |
| EN-E39 | Current .ksd serialization | world0..world9, character0..character15 in client save management; dedicated world0.ksd observed in wrapper source. Not ten simultaneous DS worlds; verify import/start selection. |
| EN-E40 | Legacy format conversion | Legacy 3ad85aea, rotated suffixes and -index; official 1.0 save migration to new format; preserve old complete generation, no filename-only rename or backward compatibility assumption. |
| EN-E41 | Account and cloud boundaries | global.ksd account subscriptions/chat/user data; client local Saved Games path or Steam userdata/1203620/remote; operator does not own player's character or cloud state. |
| EN-E42 | Native age-tier rollback | Ten .backup-0..9 slots at 30s, 2m, 8m, 32m, 2h, 9h, 1d, 6d, 23d, 91d; older FAQ five-minute save cadence not same as current backup cadence. |
| EN-E43 | Restore mechanics | Copy complete original folder, choose slot/timestamp, restore offline copy of .ksd after removing .backup-X suffix; world0.ksd dedicated path lead, verify world and join before replacing production. |
| EN-E44 | Save flush evidence | Official closing world/game overwrites main file; server signal and flush ordering untested, do not treat kill as save. |
| EN-E45 | World import/export | User-owned local/hosted world, correct current vs legacy format, offline staged transfer and source backups, no client/character overwrite or unauthorized sharing. |
| EN-E46 | Scope limitations | No documented native RCON, stdin, telnet, REST, Workshop/mod SDK, PS3, PC/PS5 crossplay; LAN/public unsupported combinations and actual DS platform capabilities marked unknown. |

## Documentary closure and later isolated acceptance conditions

1. Verify authorized acquisition, actual package/readme and platform/build metadata, dependencies, current config defaults and supported host profile. No executable test or game files acquired in this pass.
2. Validate all intended top-level and nested paths, preset/units/enums, readme-versus-data conflicts, removed fishing key, unverified updraft key, generated schema/mutation and unknown-key retention, tag/ban structures and role defaults.
3. Verify local bind, backend registration, external reachability, query signals, actual compatible client arrival, password group, each permission and reserved slots. Test player-count source and unknown results separately. PS5 host support and current crossplay not certified.
4. Generate test progress, observe CPU/memory/disk/network, native save cadence and close behavior; prove shutdown, restart, backup and rollback through actual client observation. Preserve version-specific world/character boundary and validate old-to-1.0 migration on copies.
5. Validate update preconditions and client/server/mod compatibility, interruption/retry, preserve known-good world/config/bans, avoid unsafe silent upgrades/regeneration. Test native Windows independently; test Wine/Proton and optional wrapper/extension combinations only if selected, isolated from untrusted code and production data.
6. No supported native remote command API identified. Treat open questions as validation backlog, not implemented functionality. No architecture, adapter/API contract, install, deployment, operating system preference or integration priority chosen by this research. Owner's AzerothCore and FFXI first-functional cohort after all-target comparison remains unchanged. Next discovery: Palworld, in existing register sequence.
