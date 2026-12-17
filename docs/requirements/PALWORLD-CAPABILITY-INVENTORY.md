# Palworld — independent capability inventory

**Date:** 2026-12-17  
**Status:** Documentary discovery complete for this selected game family. Native Windows/Linux, official container, PC and console client targets, historical and current releases are subprofiles, not additional selected families/editions. No package acquisition, deployment, runtime certification, architecture or mod adoption authorized.

## Primary evidence and release scope

- Publisher [server requirements](https://docs.palworldgame.com/getting-started/requirements/), [deploy](https://docs.palworldgame.com/getting-started/deploy-dedicated-server/), [server types](https://docs.palworldgame.com/getting-started/about-server/), [connect](https://docs.palworldgame.com/getting-started/connect-server/). Native Windows 64-bit and Linux 64-bit; Windows Steam Tools or SteamCMD anonymous app 2394010, Linux SteamCMD, official Docker distribution. Client app 1623730 separately acquired and entitled. Direct dedicated server and community listed server use the same server process; Xbox/PS5 clients require community listing. Steam, Windows Microsoft Store/Xbox, Mac and PS5 are documented clients, not equivalent host platforms. No PS3 profile. [Epic Games Store launch announcement](https://www.pocketpair.jp/en/game-news/palworld-launches-on-the-epic-games-store-december-15/) adds current client acquisition profile; secondary sample reports Epic platform token while official configuration lists four; actual Epic dedicated connectivity unverified.
- [Official 1.0 launch](https://store.steampowered.com/news/app/1623730/view/686383649529010623) July 10 2026; [1.1 Side by Side](https://pocketpair.jp/en/game-news/palworld-side-by-side-is-out-now/) Dec15 2026. [SteamDB public build 27199143](https://steamdb.info/app/2394010/depots/) (Dec15), Windows depot 2394011 **5.38 GiB installed / 4.36 GiB compressed**, Linux depot 2394012 **4.48 GiB / 4.18 GiB**. Windows filtered with redist 5.45/4.38 GiB; Linux shared redist 106.13 MiB installed/35.03 MiB compressed (additional dependency size). Unfiltered dual-platform 10.03/8.59 GiB is not per-platform size. Temporary patch, SteamCMD, runtime/container, saves, logs, mods and backups extra. Separate client download. Publisher [official Docker pinned cdc7e56](https://github.com/pocketpairjp/palworld-dedicated-server-docker/tree/cdc7e563e07908624c34f72aa3401fb2deb96e69) updated to image v1.1.0.106683; secondary launch-day real host [reports REST game version same](https://tickserv.com/guides/palworld-1-1-dedicated-server). No binary or actual package sample downloaded.
- Publisher 4+ CPU cores recommended, 16 GB memory, larger deployments >32 GB recommended, 8 GB boot possible but increased OOM risk, fast SSD necessary for safe storage IO; UDP 8211 configurable. No authoritative guaranteed per-player bandwidth found. Official guide discourages Docker Desktop due IO. No hardware allocation or performance certification. Current docs indicate legacy multithread flags may hurt performance since 1.0 despite Steam/official Compose examples including them; measure rather than automatically apply.
- [Configuration](https://docs.palworldgame.com/settings-and-operation/configuration/), [arguments](https://docs.palworldgame.com/settings-and-operation/arguments/), [commands](https://docs.palworldgame.com/settings-and-operation/commands/), [PvP](https://docs.palworldgame.com/settings-and-operation/pvp/), [technology IDs](https://docs.palworldgame.com/settings-and-operation/technologyids/), [mod lifecycle](https://docs.palworldgame.com/settings-and-operation/mod/), [REST API](https://docs.palworldgame.com/api/rest-api/palwold-rest-api/), [RCON](https://docs.palworldgame.com/api/rcon/): current 1.1.0 guide, eight previous documentation versions compared. Native 12 REST operations including gated actor data, 14 native game commands, 96 official parameter rows; more shipped keys reported but unverified. RCON deprecated and expected removal; limited character encoding. REST Basic Auth LAN-only guidance; world actor/roster data contains sensitive positions and IP, no public exposure. Trial PvP not covered by vendor support; official Workshop server mods only Windows. New destructive /DestroyPlayerBuilding command is in-game admin only per secondary test (RCON rejected; REST not documented).
- [Backup/save layout](https://puranode.com/guides/palworld-server-backup-restore/), [1.0.5 paths](https://loafhosts.com/guides/palworld-save-file-location/), [migration](https://www.gamehostbros.com/guides/games/palworld/upload-save). Current publisher native backup toggles and cadence; actual file layout and migration primarily secondary evidence, confirmed new world layout by 1.1 secondary test; no personal game/state touched. Selected world GUID and linked player records, INI and potential WorldOption.sav overrides, global Palbox import/export independent. 1.1 load compatibility report [BiomeHost test](https://biomehost.com/palworld-1-1/) observed one prior world loading, no universal rollback or migration guarantee.
- [Versioned configuration and operating-interface catalogue](PALWORLD-CONFIGURATION-CATALOGUE.md) records all 96 official INI key rows, four extra PvP fields, 66 REST settings fields, all documented endpoints and game commands, native mod parameters, 588 technology ID vocabulary records (complete publisher table verified) and pinned community wrapper source (118 setting mappings, 166 env keys, 12 Engine.ini variable-bearing rows). Secondary current shipped-sample counts 123 vs 134 and two named extra leads recorded as unresolved; main-table vs sample vs API distinctions. [Pinned optional wrapper](https://github.com/thijsvanloef/palworld-server-docker/tree/184a5645cc32c4055654f1cf7284007929e7d403) predates current release. No wrapper, DLL or plugin adopted.

## Grouped requirements

**109 candidate groups — 18 common, 28 optional/conditional, 63 Palworld-specific.** Classifications tentative until simultaneous cross-game comparison. Detailed evidence counts separate from candidate groups.

### Common requirements

| ID | Candidate group | Requirements and boundaries |
|---|---|---|
| PAL-C01 | Authorized acquisition | Official dedicated server package separate from authorized player client, acquisition/cache integrity and licensing; no binaries/assets/private player data in Git. |
| PAL-C02 | Install lifecycle | Distinguish acquire, resume/retry/repair, validation and update from startup. Preflight bandwidth, disk/temp space and prerequisites; explicit maintenance authority. |
| PAL-C03 | Host compatibility | Operator Linux/Windows independent of host OS; native Windows/Linux x64 and separate compatibility/container, no native Mac/ARM assumption. |
| PAL-C04 | Instance identity | Deployment, package, advertised name, world GUID, save path and credentials independently identified; prevent cross-instance endpoint/path collision. |
| PAL-C05 | Config provenance | Sample, live INI, CLI, world-specific overrides, mods, environment and API readback are different sources. Track desired/persisted/effective independently. |
| PAL-C06 | Typed config editing | INI tuple syntax, exact keys, escaping, nested lists, bools/enum/units/sentinels, unknown preservation and offline atomic changes. Invalid config not authority to regenerate. |
| PAL-C07 | Secret handling | Join password, admin password and third-party credentials distinct; redact commands/files/env/logs/backups, rotate and avoid Git. |
| PAL-C08 | Endpoint plan | Game, listing, admin, optional query, host bindings and transport; NAT/firewall/CGNAT/external platform registration independently verified. |
| PAL-C09 | Service readiness | Package/deps, process ready, loaded correct world, listening socket, directory list, authenticated client join and actual game play independently proved. |
| PAL-C10 | Graceful stop | Warn and save, schedule tested stop, wait for exit and durable save evidence. Force emergency stop distinct from graceful maintenance. |
| PAL-C11 | Supervision | Intentional stop vs crash, bounded backoff/retry, service ownership, no inadvertent update on restart. Scheduled jobs and owner intent not conflicting. |
| PAL-C12 | Telemetry | Host CPU/RAM/disk/network and engine/game metrics separate; player count confidence, logs, world identity, lag/save duration and unavailable status. |
| PAL-C13 | Persistence scope | Separate game binaries, live config, selected world metadata and player records, generated mods, bans, logs/cache, private credentials and backups. |
| PAL-C14 | Backup authorization | Select consistency set, snapshot proof and independent destinations with capacity/hash/retention; native rotated copies are not external disaster recovery. |
| PAL-C15 | Recovery workflow | Preserve source/current copies, stage matched version/identity/metadata, restore and verify isolated login/world/player progression before release. |
| PAL-C16 | Maintenance coordination | Schedule warnings/occupancy, snapshot, install patch, validate compatibility, observe first startup and restore path; no implicit version change. |
| PAL-C17 | Authority and audit | Distinguish read, moderation, gameplay manipulation, service/process and destructive state changes; selected target identity, consent, outcome and audit. |
| PAL-C18 | Cross-platform design gate | User one-active-deployment preference vs other operators' concurrency; no design/host/adapter/runtime selected before all 20-family comparisons. |

### Optional or conditional requirements

| ID | Candidate group | Requirements and boundaries |
|---|---|---|
| PAL-O01 | Windows Steam profile | Official Tools distribution, Steam launch selection, Windows firewall/router; role/process account independence. |
| PAL-O02 | Windows SteamCMD profile | App 2394010 anonymous; selected install root, native PalServer.exe and prerequisites/runtime redists. |
| PAL-O03 | Linux SteamCMD profile | Native x64 PalServer.sh, Linux distribution and runtime/files/permissions/firewall; isolate root and service identity. |
| PAL-O04 | Publisher Docker image | Official GHCR tag v1.1.0.106683, pinned sample, verify digest/license/runtime and exact package provenance; not a community wrapper. |
| PAL-O05 | Official container volume | Bind ./Saved to /pal/Package/Pal/Saved, helper read-only and chown to service account; image vs persistent data separate, verify ownership. |
| PAL-O06 | Official container maintenance | Stop/down, back up, explicit image-tag change, up/logs; review IO and rollback, Docker Desktop discouraged due corruption risk. |
| PAL-O07 | Dedicated direct endpoint | PC supported direct IP/port workflow, no game-client host process; verify each client build/platform transport. |
| PAL-O08 | Community listing | Same dedicated server with publiclobby flag, registered browser listing, advertised public IP/port separate from bind; Xbox/PS5 require community mode. |
| PAL-O09 | Cross-platform admission | Steam, Microsoft Store/Series Xbox, PS5, Mac documented; Epic client launches Dec15, fifth token reported, current direct/listing and identity behavior unverified. |
| PAL-O10 | Historical platform profiles | 0.5 archive shows PS5 dedicated crossplay unavailable then, 1.1 lists PS5; legacy client target and access not inferred from modern behavior. |
| PAL-O11 | Legacy RCON | Deprecated TCP 25575 enabled optionally; upcoming removal, multibyte username truncation, REST alternative; supported command subset test. |
| PAL-O12 | REST interface enablement | Explicit RESTAPIEnabled, RESTAPIPort default report 8212, Basic Auth, restricted LAN. No publicly exposed credential or arbitrary admin endpoint. |
| PAL-O13 | World actor interface | Additional CLI opt-in over REST, snapshot of runtime actors and positions, sensitive/private data and potentially high load; not complete save. |
| PAL-O14 | Optional community Docker | Pinned third-party image source, native Linux and optional Windows-via-Wine profile, UID/GID and env compile lifecycle; trust, not publisher-support claim. |
| PAL-O15 | Wrapper configuration | 118 mapping rows plus separate 166 env keys and 12 engine variable lines; missing current main-table fields, pre-1.1 template. Do not silently regenerate or trust defaults. |
| PAL-O16 | Wrapper update policy | UPDATE_ON_BOOT example true, setup-only and scheduled update; branch/depot choices and version identity, approval not implied by wrapper defaults. |
| PAL-O17 | Wrapper auto-reboot | Cron, warnings, check/override occupancy and external supervisor interaction; separate intentional stop. |
| PAL-O18 | Wrapper auto-pause | Optional idle pause and wake/knock behavior; paused is not stopped or ready, account for external availability and maintenance. |
| PAL-O19 | Wrapper backups | REST save before tar.gz of Saved excluding backup directory; config/bans included where inside Saved, Mods outside; age cleanup and consistency/hashes. |
| PAL-O20 | Wrapper restore | Archive selection and copy current Saved before replacement, API shutdown and rollback prompt; offline validation, no blind deletion. |
| PAL-O21 | Wrapper stop handling | REST shutdown and SIGTERM fallback explicitly no-save, waits backup/restore processes; verify durable result and independent forced-stop authority. |
| PAL-O22 | Wrapper observability | Player polling/log filtration/host process vs native REST; Discord notification messages/URLs external and private; no automatic disclosure. |
| PAL-O23 | Wrapper engine tuning | Separate Engine.ini Unreal tick/net speed/frame limits, conditions, risk and validation; no automatically applied behavior. |
| PAL-O24 | Unofficial ARM emulation | Community box64 startup lead; not native ARM server, measure emulation/runtime compatibility and performance. |
| PAL-O25 | Native Windows Workshop | Publisher Windows-only server mods, package compatibility and native managed deployment; native Linux does not imply Windows mod support. |
| PAL-O26 | Community mod compatibility | Wine Windows-server mod option, UE4SS/PalSchema/PalDefender and mod staging/journal, separate executable/OS/extension profile; no implied certification. |
| PAL-O27 | Historical save tools | Old cheahjs save tools and xNul host save fix evidence leads; cannot promise support for latest 1.1, test only on copies and obtain approval. |
| PAL-O28 | Co-op migration | Local player-hosted world directory and account/host GUID conversion; distinguish from dedicated server relocation; no console cloud extraction support assumed. |

### Palworld-specific requirements

| ID | Candidate group | Requirements and boundaries |
|---|---|---|
| PAL-E01 | Current release profile | 1.1 Side by Side Dec15, docs 1.1.0, Steam BuildID 27199143, official image game tag v1.1.0.106683; live API reported same version secondary, no runtime test. |
| PAL-E02 | Native server package sizing | Windows depot 2394011 5.38 GiB installed/4.36 GiB DL; Linux 2394012 4.48/4.18; per-platform shared redistributables additional, not summed both OS; client app 1623730 separate. |
| PAL-E03 | Official resource envelope | 4+ CPU cores recommended, 16GB RAM, >32GB recommended larger deployments, 8GB only bootable with OOM risk; fast SSD, official slow storage corruption warning. Actual load measured later. |
| PAL-E04 | First-run config generation | Start creates Saved/Config platform directory; DefaultPalWorldSettings.ini reference not effective; stop, stage and edit actual PalWorldSettings.ini. |
| PAL-E05 | INI schema | [/Script/Pal.PalGameWorldSettings] OptionSettings tuple, 96 official key rows incl deprecated field, versioned references 0.1.5.1–1.1.0; 123 vs 134 secondary sample counts unresolved. |
| PAL-E06 | Launch arguments | Nine main documentation rows / 11 tokens + workshopdir and NoMods; CLI port/player/listing/log settings and precedence with INI and selected world. |
| PAL-E07 | Thread policy | Legacy -useperfthreads/-NoAsyncLoadingThread/-UseMultithreadForDS and worker count; official 1.0+ advises omission may improve performance despite Steam/Compose examples. |
| PAL-E08 | Game/listing ports | UDP 8211 default; CLI port and PublicPort/publicport not equivalent, public IP override only community. Query port 27015 optional wrapper, not proven stock public requirement. |
| PAL-E09 | Server identity and slot controls | ServerName/Description, ServerPlayerMaxNum and -players=32 example; distinct capacity vs co-op limit and constraints, no unsupported universal max. |
| PAL-E10 | Platform credential separation | ServerPassword join vs AdminPassword in-game/RCON/REST, bUseAuth legacy/read-schema lead, platform entitlements and identities; preserve secure default. |
| PAL-E11 | CrossplayPlatforms schema | Official four-value list, secondary shipped five including Epic launch; deprecated AllowConnectPlatform superseded. Require supported token and actual join, legacy differences. |
| PAL-E12 | Client mods policy | bAllowClientMod controls admission; separate native installed server mods, client dependency and platform eligibility. |
| PAL-E13 | Chat/log/visibility | LogFormatType Text/Json and -logformat, ChatPostLimitPerMinute, show player list and join/leave, display building creator ID; potentially personal identifiers. |
| PAL-E14 | Voice communication | bEnableVoiceChat and two attenuation distances; verify units and privacy expectations. |
| PAL-E15 | Native backup toggle | bIsUseBackupSaveData, disk IO impact; separate native rotation and external archive, not implicit maintenance approval. |
| PAL-E16 | Native backup retention | 5 x 30sec, 6 x 10min, 12 x hourly, 7 x daily (30 slots); native backup/world dated structure lead and actual retention test. |
| PAL-E17 | World selection and GUID | SaveGames/0/<world GUID>, DedicatedServerName in GameUserSettings.ini; GET /info worldguid; mismatched ID can silently create new world. |
| PAL-E18 | World consistency set | Level.sav and LevelMeta.sav, Players/<GUID>.sav, guild/base/member/Pals state and selected world metadata. Never restore only Level.sav blindly. |
| PAL-E19 | World-specific options | WorldOption.sav may override INI incl imported co-op world. Retain original and inspect/explicitly change on staged copy; no automatic deletion. |
| PAL-E20 | Character boundary | Per-world player saves and world-linked ownership; accountName/userId/playerId distinct. No general independent character transfer guaranteed. |
| PAL-E21 | Global Palbox | Separate bAllowGlobalPalboxExport and Import permit Pal data transfer, cross-world balance/ownership concerns; not character or whole-world migration. |
| PAL-E22 | Ban storage | Local banlist.txt under Saved/SaveGames secondary, BanListURL REST-schema/legacy lead and external policy; exact format/cross-platform normalization, readback and persistence test. |
| PAL-E23 | Native save durability | /Save or POST /save then verify writes/player records, save vs backup vs shutdown; 30-second AutoSaveSpan reported shipped sample, not current primary main INI table. |
| PAL-E24 | Configuration capacity: bases | BaseCampMaxNum total, BaseCampMaxNumInGuild default 4 max 10, BaseCampWorkerMaxNum max 50; increases load and gameplay state. |
| PAL-E25 | Structure limits | MaxBuildingLimitNum official per-player description vs secondary per-base; MaxBuildingLimitNumPerPlayer and MaxProductionReservationNum additional leads; verify exact scope and defaults. |
| PAL-E26 | Replication and physics | ServerReplicatePawnCullDistance 5000–15000cm, PhysicsActiveDropItemMaxNum, ItemContainerForceMarkDirtyInterval; resource/behavior tradeoffs. |
| PAL-E27 | Guild inactivity deletion | bAutoResetGuildNoOnlinePlayers plus AutoResetGuildTimeNoOnlinePlayers, automatically deletes structures/base Pals; off/on destructive policy and time/unit verification. |
| PAL-E28 | Guild capacity/cooldown | GuildPlayerMaxNum, GuildRejoinCooldownMinutes, wrapper-only auto transfer master threshold/interval and processing cap; no native guild REST write claim. |
| PAL-E29 | Base/world building rules | Enemy camp proximity, bBuildAreaLimit, base boundary visibility polarity, building damage/decay and optional HP lead; verify effect existing structures. |
| PAL-E30 | Character stats | Five stat allocation toggles, attack/health/stamina/weight/work speed; distinct from numerical scaling. |
| PAL-E31 | Travel/start/logout rules | Fast travel, only base-to-base, map start selection and persisted sleeping actor after logout; changes gameplay/raid and offline state. |
| PAL-E32 | Hardcore and Pal loss | bHardcore, bCharacterRecreateInHardcore, bPalLost; irreversible death/loss toggle distinct from normal respawn/drop. |
| PAL-E33 | Death and respawn | Four DeathPenalty enums and separate other-guild pickup, respawn cooldown threshold and multiplier; default examples vs runtime, irreversible player-state effects. |
| PAL-E34 | Randomized spawning | RandomizerType None/Region/All, seed and wild level random, version-sensitive map/spawn state; no guaranteed identical old world after update. |
| PAL-E35 | Player/Pals rates | Attack/defense, stamina/hunger, natural and sleep regen for player and Pals; preserve exact typo spellings and multiplier semantics. |
| PAL-E36 | Experience/capture/spawn | ExpRate, PalCaptureRate, PalSpawnNumRate and workload; validate bound and difficulty impact. |
| PAL-E37 | Resource/production balance | Collection drop/node HP/respawn, enemy item drop, grazing production, item weight/corruption/equipment durability, egg hatch hours; independent fields. |
| PAL-E38 | World time/events/fishing | Day/night progression, supply/meteor interval minutes, FishingDifficultyRate .1–1; invader attacks; explicit version/clocks. |
| PAL-E39 | Trial PvP bundle | bIsPvP, bEnablePlayerToPlayerDamage and bEnableDefenseOtherGuildPlayer all enabled; experimental unsupported by publisher, effects include base attacks/chest access and missions disabled. |
| PAL-E40 | PvP optional controls | Aim assist example contradiction, stats, travel, logout, build, base/guild and loot policy; not default or supported PvP guarantee. |
| PAL-E41 | PvP rewards and map | PvP special item ID/quantity/enable and location/item count display for bases/players; game visibility privacy and irreversible state. |
| PAL-E42 | Technology deny vocabulary | DenyTechnologyList tuple and 588 publisher distinct ID rows; exact IDs by version, existing unlock impact test rather than blanket disabling. |
| PAL-E43 | Native commands elevation | 14 documented in-game commands; /AdminPassword after configured secret, not the same as host authority; verify whether native or RCON/REST available. |
| PAL-E44 | Native moderation and notice | Broadcast, KickPlayer, BanPlayer, UnBanPlayer, /ShowPlayers and /Info; cross-platform identifiers, action result and audit; no display-name match. |
| PAL-E45 | Player movement/spectator | TeleportToPlayer, TeleportToMe and ToggleSpectate in-game; changes player session, access limited and scope precise. |
| PAL-E46 | Structure destruction command | New 1.1 /DestroyPlayerBuilding PlayerUID or UserId, ALL structures owned by target; explicit distinct destructive action, backup and identity review, secondary RCON rejection, no REST equivalent. |
| PAL-E47 | Native lifecycle commands | /Save, /Shutdown with wait/message, /DoExit forced; separate return vs durability and process exit. |
| PAL-E48 | REST authentication and version | 12 operations, spec v0.2.0.0 within docs 1.1.0, credential and protocol restrictions, HTTP 200/400/401 uncertainty, no native role-specific read-only token evidenced. |
| PAL-E49 | REST info | GET /info version/name/description/worldguid; identify actual world/version, not sufficient for join. |
| PAL-E50 | REST players | GET /players 10 fields including account, world player and cross-platform user IDs, IP, ping, coords, level, buildings; scope, privacy, distinct identifiers. |
| PAL-E51 | REST settings | GET /settings 66 documented typed fields vs 96 written-table entries, 18 read-schema only, 48 INI-only; no write endpoint, partial effective readback. |
| PAL-E52 | REST metrics | GET /metrics FPS, frametime ms, players/max, uptime sec, bases, game days; time/base units and engine vs host separate. |
| PAL-E53 | REST world actor data | GET /game-data opt-in; local-time timestamp, FPS/average FPS, Character/PalBox actors, trainer/guild IDs/actions/positions/HP and IP; privacy/load/retention. |
| PAL-E54 | REST announcements | POST /announce required message; game-wide effect, no automatic spam, user authorization and outcome. |
| PAL-E55 | REST moderation | POST /kick, /ban userid required and optional message, /unban userid; case-sensitive field and actual target resolution. Persistent enforcement validate, not blindly retry. |
| PAL-E56 | REST lifecycle | POST /save, /shutdown waittime required message optional, /stop forced; no documented restart endpoint; timeout/response not durability proof. |
| PAL-E57 | Native REST limitations | No listed config write/guild edit/arbitrary command/mod install/restore/teleport/destroy REST endpoint. No unauthorized substituting RCON or file mutation. |
| PAL-E58 | Workshop catalog/source | Mods/Workshop folder scanning or WorkshopRootDir/CLI absolute path, Info.json PackageName rather than folder/ID, version/server install rules and dependencies. |
| PAL-E59 | Workshop selection and deployment | PalModSettings.ini first generated; bGlobalEnableMod, repeated ActiveModList names, -NoMods; restart auto-deploy or remove/redeploy version-changed package via manifest. |
| PAL-E60 | Workshop install paths | ManagedMods InstallManifest and UE4SS/Lua/PalSchema/LogicMods/Paks target folders; code privilege/hashes/licenses, no implicit mod acquisition/distribution. |
| PAL-E61 | Workshop state rollback | Separate mods outside Saved volume, dependency versions, native Windows-only scope and client mods. Test migration/removal and save consequences; no automatic mod maintenance. |
| PAL-E62 | Patch and platform validation | Direct/registered PC and documented console routes; no mobile/PS3 profile inferred, Epic launch and Xbox/PS5 actual joins, matching client build; 1.1 destructive command change and old saves test. |
| PAL-E63 | Documentation versus package conflict | Official 96 keys, REST 66, pinned template 118, current secondary 123 vs 134, no installed schema extraction; do not fabricate extra key/range or default. |

## Documentary completion and future validation backlog

- Confirm actual authorized current packages for Windows and Linux plus official container if chosen; obtain isolated native config sample and inspect full shipped OptionSettings key set, values, ranges, and platform-specific precedence. Compare with 96 primary keys, 118 wrapper mapping and conflicting secondary reports. Do not assume archived guides prove current support or historical builds remain available.
- Verify bind/advertisement/discovery and real connection per eligible client platform (including Epic if supported), credential and admin moderation ID mapping, all advertised native command/API results and actual private endpoint behavior. Distinguish legacy RCON deprecation and current REST paths; protect sensitive payload data. Test actor snapshot costs separately.
- Confirm baseline loaded world GUID and player records, settings precedence incl WorldOption.sav, Save API response vs durable consistency, native rolling slots, restore and recovery from interruptions. Test new blank world prevention, migration/import and rollback only on copies; verify player progression, ownership, guild/bases and bans. Do not edit personal or remote data as part of discovery.
- Verify official Windows-only Workshop mod server profile on matching version and client requirements if selected. Study trust, license, controlled launch/update and recovery before adoption. Native Linux and optional Windows-under-Wine/ARM emulation are different profiles. Benchmark selected current configuration and workload on actual target hardware; no capacity or suitability guarantee.
- No requirement design, package acquisition, install, game-content distribution, adapter, interface or architecture approved. User's initial first-functioning AzerothCore and FFXI cohort remains deferred until all target requirements comparison and design review. Next: Project Zomboid.
