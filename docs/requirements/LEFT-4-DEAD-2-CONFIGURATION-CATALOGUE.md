# Left 4 Dead 2 — configuration and operational evidence catalogue

**Discovery date:** 2026-12-17. **Documentary only.** Companion to [capability inventory](LEFT-4-DEAD-2-CAPABILITY-INVENTORY.md). No dedicated-server binary, client, Workshop item, game asset or plugin installed or copied. No runtime compatibility certification, deployment or implementation. Do not equate a setting name in a mixed-module dump with an exposed, writable dedicated-server control.

## 1. Distribution, host runtime and compatibility

Valve distributes the dedicated server independently via SteamCMD app **222860**, with anonymous installation reported. Client app **550** is a separate entitlement and acquisition. [Dedicated SteamDB app/depot metadata](https://steamdb.info/app/222860/depots/) (secondary mirror, inspected December 17) reports public build 26770943, published November 24, 2026 (built November 18); [client app history](https://steamdb.info/app/550/history/) reports build 26770911. Build numbers differ intentionally; compatibility is tested, not equality of app IDs or build IDs. Valve's [official news for app 550](https://store.steampowered.com/news/app/550) reports November 24 security/exploit fixes. Preserve release/branch/depot manifest identity and update notes; unknown rollback availability, no downgrade promise.

| Depot | Role | Installed GiB/MiB | Compressed transfer estimate |
| --- | --- | --- | --- |
| 222861 | Shared content | 8.89 GiB | 4.32 GiB |
| 222862 | Windows | 154.01 MiB | 59.05 MiB |
| 222863 | Linux | 232.15 MiB | 73.49 MiB |
| Shared + Windows | Estimated single OS | 9.04 GiB | 4.38 GiB |
| Shared + Linux | Estimated single OS | 9.12 GiB | 4.39 GiB |
| All depots | Not one host install | 9.27 GiB | 4.45 GiB |

These are snapshot estimates, not guaranteed transfer sizes or free-space budgets. Reserve staging, temporary, log, add-on and backup capacity. [SteamCMD reference](https://developer.valvesoftware.com/wiki/SteamCMD) and [LinuxGSM L4D2](https://linuxgsm.com/servers/l4d2server/) describe installation. Download/update/validate are separate authorized operations; validation can overwrite edited distribution files, external content and native runtime extensions need separate compatibility checks. Files are outside Git; Steam credentials/tokens and player data are not exported.

Linux native x86 32-bit Source dedicated host: launcher `srcds_run` / `srcds_linux`; Windows native x86 `srcds.exe`. On a 64-bit Linux distribution confirm 32-bit loader, libstdc++/libgcc and any SDL2 i386 runtime dependencies (for example Debian/Ubuntu lib32gcc-s1, lib32stdc++6, libsdl2-2.0-0:i386; distro/version dependent). Confirm filesystem, executable and writable user directories, OS libraries, glibc and plugin ABI. No current publisher hardware minimum for this dedicated server was independently established; community RAM/core recommendations are sizing leads only. Measure CPU/frame timings, RAM, transfer bandwidth, map-loading peaks and concurrent deployments; no host selection. Compatibility layers/containers are optional profiles, not needed for native Linux/Windows.

## 2. Startup arguments and configuration hierarchy

The pinned LinuxGSM profile in section 8 uses `-game left4dead2 -strictportbind -ip ... -port ... +clientport ... +map ... +servercfgfile ... -maxplayers ...`. Source launch syntax uses minus options versus plus console commands/settings. Record explicit argv, working directory, executable, app/branch and effective command transcript with secrets redacted. Additional leads: `-console`, `-condebug`, `-debuglog`, `-nomaster`, `-high`, `-insecure`, `+mp_gamemode`, `+sv_gametypes`, `+sv_search_key`, `+sv_hibernate_when_empty`. Do not silently enable insecure mode, cheats or elevated priorities. Treat `-tickrate`, arbitrary tick extensions and Steam game-server token arguments as unverified for this title/build. `maxplayers` appears as an engine **command**; distinguish command, launch flag, reported visible capacity and actual mode limits. `sv_maxplayers` is not present in the indexed native dump; optional extensions supply this name. The apparent generic Source `sv_setsteamaccount` is likewise absent; some hosting guides conflict on required versus optional tokens and even use the wrong app ID (222840 is original L4D server). [Generic Steamworks GameServer API](https://partner.steamgames.com/doc/api/ISteamGameServer) supports anonymous and login-token flows in general; prove L4D2 requirement on the actual package rather than impose credentials.

Configuration layers include distribution defaults, `left4dead2/cfg/server.cfg`, `autoexec.cfg`/explicit `exec` files, map/mode/lobby settings, runtime console, administrator commands, map-start reapplies, optional SourceMod generated cfgs and VScript. Determine effective values and order per server, including map resets and lobby-driven changes; record which settings apply live, next map, restart, plugin reload or only via launch. Never infer a flat scalar merge. Preserve config syntax/quoting, unknown keys and intentional comments. Native sample active keys in the pinned external wrapper config: `hostname`, `rcon_password`, `sv_password`, `mapcyclefile`, `sv_lan`, `sv_logfile`, `sv_logbans`, `sv_voiceenable`, `sv_alltalk`. They are a sample, not all defaults. Server CFG may be reexecuted at map change. `cfg/banned_user.cfg` and `cfg/banned_ip.cfg` must be loaded before writing ban state; verify list before `writeid` / `writeip`. `motd.txt`, `host.txt`, `mapcycle.txt`, `addonconfig.cfg` are separate file roles; map cycle is not necessarily campaign mission sequence.

## 3. Native name/flags evidence — full index

[Community extracted command and ConVar listing](https://convars.l4d2node.org/) is binary-derived and mixes server, client, engine, matchmaking and matchmaking-dedicated scopes. Dump build/date and extraction accuracy not proven against November package. We parsed 4,193 distinct names (3,326 ConVars, 867 commands), across source lines 47–4371 of the inspected page representation, including the exact reported module-scope name, reported flags and parameter hint (not a command signature). All names indexed once:
- [Native index 01](LEFT-4-DEAD-2-NATIVE-INDEX-01.tsv) — 1,400 rows.
- [Native index 02](LEFT-4-DEAD-2-NATIVE-INDEX-02.tsv) — 1,400 rows.
- [Native index 03](LEFT-4-DEAD-2-NATIVE-INDEX-03.tsv) — 1,393 rows.

| Reported module scope | Name count |
| --- | --- |
| `cl` | 1261 |
| `srv` | 1842 |
| `eng` | 565 |
| `srv cl` | 438 |
| `eng cl` | 20 |
| `mm` | 30 |
| `srv eng cl` | 8 |
| `mmds mm` | 27 |
| `srv eng` | 2 |

The 25 reported flag kinds are `FCVAR_ACCESSIBLE_FROM_THREADS`, `FCVAR_ARCHIVE`, `FCVAR_CHEAT`, `FCVAR_CLIENTCMD_CAN_EXECUTE`, `FCVAR_CLIENTDLL`, `FCVAR_DEVELOPMENTONLY`, `FCVAR_DONTRECORD`, `FCVAR_GAMEDLL`, `FCVAR_HIDDEN`, `FCVAR_MATERIAL_SYSTEM_THREAD`, `FCVAR_NEVER_AS_STRING`, `FCVAR_NONE`, `FCVAR_NOTIFY`, `FCVAR_NOT_CONNECTED`, `FCVAR_PRINTABLEONLY`, `FCVAR_PROTECTED`, `FCVAR_RELEASE`, `FCVAR_REPLICATED`, `FCVAR_SERVER_CANNOT_QUERY`, `FCVAR_SERVER_CAN_EXECUTE`, `FCVAR_SPONLY`, `FCVAR_SS`, `FCVAR_UNLOGGED`, `FCVAR_UNREGISTERED`, `FCVAR_USERINFO`. Counts overlap: 2,088 cheat-flagged, 286 development-only, 19 hidden. PROTECTED, SERVER_CANNOT_QUERY, NOT_CONNECTED and other flags are semantic clues, not an authorization scheme. DONTRECORD is not a privacy guarantee. No string defaults inferred from pointer-like numeric extractions. No engine code, original game art, mission files or textual dump descriptions reproduced. The index captures names and technical metadata only.

### 3.1 Selected operational ConVars (62 observed name leads)

Unqualified numbers below are **reported dump values**, not verified current defaults, recommended settings, typed booleans or runtime-supported domains. Ranges appear only where reported. String values with ambiguous extraction deliberately withheld. Missing expected names remain unverified. Confirm with server-side help/query and observe runtime apply behavior. A development-only/cheat/replicated control might not be settable by a normal operator.

| Name | Scope | Reported value lead | Parameter hint | Flags |
| --- | --- | --- | --- | --- |
| `hostname` | eng | string; runtime value/default unresolved | none | NONE |
| `rcon_password` | eng | string; runtime value/default unresolved | none | DONTRECORD, RELEASE, SERVER_CANNOT_QUERY |
| `sv_password` | eng | string; runtime value/default unresolved | none | PROTECTED, NOTIFY, DONTRECORD, RELEASE |
| `sv_lan` | eng | `0` | none | NONE |
| `sv_allow_lobby_connect_only` | eng | `1` | none | NONE |
| `sv_steamgroup` | eng | string; runtime value/default unresolved | none | NOTIFY, RELEASE |
| `sv_steamgroup_exclusive` | eng | `0` | none | NONE |
| `sv_search_key` | eng | string; runtime value/default unresolved | none | NONE |
| `sv_region` | eng | `-1` | none | NONE |
| `sv_tags` | eng | string; runtime value/default unresolved | none | NOTIFY, RELEASE |
| `sv_visiblemaxplayers` | eng | `-1` | none | NONE |
| `sv_gametypes` | srv | string; runtime value/default unresolved | none | RELEASE |
| `mp_gamemode` | srv cl | `coop` | none | DEVELOPMENTONLY, REPLICATED |
| `z_difficulty` | srv cl | `Normal` | none | REPLICATED, RELEASE |
| `sv_hibernate_when_empty` | srv eng | `1` | none | NONE |
| `sv_hibernate_postgame_delay` | eng | `5` | none | NONE |
| `sv_hibernate_ms` | eng | `20` | none | NONE |
| `sv_reservation_grace` | eng | `5` | min 3, max 30 | NONE |
| `sv_reservation_timeout` | eng | `120` | min 5, max 180 | NONE |
| `sv_timeout` | eng | `65` | none | NONE |
| `sv_minrate` | eng | `5000` | min 0, max 30000 | REPLICATED, RELEASE |
| `sv_maxrate` | eng | `0` | min 0, max 30000 | REPLICATED, RELEASE |
| `sv_minupdaterate` | eng | `10` | none | REPLICATED |
| `sv_maxupdaterate` | eng | `60` | none | REPLICATED |
| `sv_mincmdrate` | eng | `0` | none | REPLICATED, RELEASE |
| `sv_maxcmdrate` | eng | `40` | none | REPLICATED, RELEASE |
| `sv_voiceenable` | eng | `1` | integer | ARCHIVE, NOTIFY, RELEASE |
| `sv_alltalk` | srv | `0` | none | NOTIFY, RELEASE |
| `sv_voicecodec` | eng | `vaudio_speex` | none | NONE |
| `sv_cheats` | eng | `0` | none | NOTIFY, REPLICATED, RELEASE |
| `sv_consistency` | eng | `1` | none | REPLICATED, RELEASE |
| `sv_pure_kick_clients` | eng | `1` | none | NONE |
| `sv_pure_trace` | eng | `0` | none | NONE |
| `sv_allowdownload` | eng | `1` | none | NONE |
| `sv_allowupload` | eng | `1` | none | NONE |
| `sv_downloadurl` | eng | string; runtime value/default unresolved | none | REPLICATED, RELEASE |
| `sv_contact` | eng | string; runtime value/default unresolved | none | NOTIFY, RELEASE |
| `sv_log_onefile` | eng | `0` | none | ARCHIVE |
| `sv_logbans` | eng | `0` | none | ARCHIVE |
| `sv_logecho` | eng | `1` | none | ARCHIVE |
| `sv_logfile` | eng | `1` | none | ARCHIVE |
| `sv_logflush` | eng | `0` | none | ARCHIVE |
| `sv_logsdir` | eng | `logs` | none | ARCHIVE |
| `sv_logblocks` | eng | `0` | none | NONE |
| `sv_logblocks_summary` | eng | `1` | none | NONE |
| `sv_logdownloadlist` | eng | `0` | integer | NONE |
| `mp_autoteambalance` | srv | `1` | integer | NOTIFY |
| `motd_enabled` | srv | `1` | none | RELEASE |
| `motdfile` | srv | string; runtime value/default unresolved | none | RELEASE |
| `hostfile` | srv | string; runtime value/default unresolved | none | RELEASE |
| `mapcyclefile` | srv | string; runtime value/default unresolved | none | NONE |
| `sv_vote_issue_kick_allowed` | srv | `1` | none | NONE |
| `sv_vote_issue_restart_game_allowed` | srv | `1` | none | NONE |
| `sv_vote_issue_change_difficulty_allowed` | srv | `1` | none | NONE |
| `sv_vote_timer_duration` | srv | `15` | none | DEVELOPMENTONLY |
| `sv_vote_creation_timer` | srv | `180` | none | REPLICATED, CHEAT |
| `sv_vote_failure_timer` | srv | `0` | none | DEVELOPMENTONLY |
| `director_no_bosses` | srv | `0` | none | CHEAT |
| `director_no_mobs` | srv | `0` | none | CHEAT |
| `director_no_specials` | srv | `0` | none | CHEAT |
| `director_no_survivor_bots` | srv | `0` | none | CHEAT |
| `director_no_death_check` | srv | `0` | none | CHEAT |

Access semantics: `sv_password` is protected but historical [Valve issue #3416](https://github.com/ValveSoftware/Source-1-Games/issues/3416) reports inconsistent password admission; not independently retested. `sv_search_key` filters lobby searches and is not a secure password. `sv_steamgroup` is a group ID string; exclusive-mode values/first-join behavior differ in historical guides and must be tested. `sv_lan`, `-nomaster` and lack of publication are not sufficient authorization. Verify direct, lobby, group, invite, full and unauthenticated admission separately. If private access cannot be demonstrated, do not label the deployment private; evaluate explicit allowlist extension or host network restriction. `sv_allow_lobby_connect_only`, reservations and their grace time affect connection paths. The lobby leader may use client-side `mm_dedicated_force_servers`; official-only quick-matching differs from community servers. Server should never depend on operator changing unrelated official servers.

### 3.2 Selected native command leads (31 observed commands)

| Name | Scope | Flags |
| --- | --- | --- |
| `map` | eng | DONTRECORD |
| `changelevel` | eng | DONTRECORD |
| `changelevel2` | eng | DONTRECORD |
| `quit` | eng | NONE |
| `sv_shutdown` | eng | NONE |
| `status` | eng | NONE |
| `stats` | eng | NONE |
| `version` | eng | NONE |
| `cvarlist` | eng | NONE |
| `help` | eng | NONE |
| `maps` | eng | NONE |
| `heartbeat` | eng | NONE |
| `log` | eng | NONE |
| `exec` | eng | NONE |
| `maxplayers` | eng | NONE |
| `sv_pure` | eng | NONE |
| `say` | srv | NONE |
| `kick` | eng | NONE |
| `kickid` | eng | NONE |
| `banid` | eng | NONE |
| `removeid` | eng | NONE |
| `listid` | eng | NONE |
| `writeid` | eng | NONE |
| `addip` | eng | NONE |
| `removeip` | eng | NONE |
| `listip` | eng | NONE |
| `writeip` | eng | NONE |
| `pause` | eng | NONE |
| `unpause` | eng | NONE |
| `users` | eng | NONE |
| `director_force_versus_start` | srv | CHEAT |

Check exact syntax/availability in server process. Status/version/stats/help are evidence and diagnostics, not guarantees of readiness. Distinguish Steam-facing A2S INFO/PLAYER/RULES from administrative TCP RCON. Query challenge, multi-packet responses, malformed packets, timeout, hibernation and source-address validation must be handled; authenticate management separately. Native RCON is not encrypted transport by default; restrict firewall/source, avoid public management listener where possible and never log credentials. See [Steam support ports](https://help.steampowered.com/en/faqs/view/2ea8-4d75-da21-31eb), [Source RCON protocol reference](https://developer.valvesoftware.com/wiki/Source_RCON_Protocol) (page not directly retrievable during this pass; protocol details still require verification). Source game/query UDP and RCON TCP commonly share port number 27015; clientport commonly 27005. Distinguish local bind/advertised/NAT/external address, outbound Steam/CDN and optional additional services; do not expose broad port ranges by default. `sv_shutdown` appears in the dump; exact schedule/semantics to verify. `quit` via console after warning/draining is the normal stop candidate; test shutdown, timeout and supervisor escalation separately.

## 4. Campaigns, modes, gameplay state and map decisions

[Community map reference](https://admin.jackz.me/docs/maps) lists 14 campaigns and 57 chapter map IDs (a historical 56 count elsewhere conflicts; the map list is the exact observed reference, not a complete server file manifest). Built-in and custom Survival/Scavenge maps, dev/test maps, mission metadata and alternate modes add separate inventory scope. Campaign IDs are technical map selectors only:
| Campaign identifier | Chapter map identifier leads |
| --- | --- |
| `c1` | `c1m1_hotel`, `c1m2_streets`, `c1m3_mall`, `c1m4_atrium` |
| `c2` | `c2m1_highway`, `c2m2_fairgrounds`, `c2m3_coaster`, `c2m4_barns`, `c2m5_concert` |
| `c3` | `c3m1_plankcountry`, `c3m2_swamp`, `c3m3_shantytown`, `c3m4_plantation` |
| `c4` | `c4m1_milltown_a`, `c4m2_sugarmill_a`, `c4m3_sugarmill_b`, `c4m4_milltown_b`, `c4m5_milltown_escape` |
| `c5` | `c5m1_waterfront`, `c5m2_park`, `c5m3_cemetery`, `c5m4_quarter`, `c5m5_bridge` |
| `c6` | `c6m1_riverbank`, `c6m2_bedlam`, `c6m3_port` |
| `c7` | `c7m1_docks`, `c7m2_barge`, `c7m3_port` |
| `c8` | `c8m1_apartment`, `c8m2_subway`, `c8m3_sewers`, `c8m4_interior`, `c8m5_rooftop` |
| `c9` | `c9m1_alleys`, `c9m2_lots` |
| `c10` | `c10m1_caves`, `c10m2_drainage`, `c10m3_ranchhouse`, `c10m4_mainstreet`, `c10m5_houseboat` |
| `c11` | `c11m1_greenhouse`, `c11m2_offices`, `c11m3_garage`, `c11m4_terminal`, `c11m5_runway` |
| `c12` | `c12m1_hilltop`, `c12m2_traintunnel`, `c12m3_bridge`, `c12m4_barn`, `c12m5_cornfield` |
| `c13` | `c13m1_alpinecreek`, `c13m2_southpinestream`, `c13m3_memorialbridge`, `c13m4_cutthroatcreek` |
| `c14` | `c14m1_junkyard`, `c14m2_lighthouse` |

Core mode IDs: `coop`, `realism`, `survival`, `versus`, `scavenge`. Numbered mutation leads (19, no mutation6 in this list): `mutation1`, `mutation2`, `mutation3`, `mutation4`, `mutation5`, `mutation7`, `mutation8`, `mutation9`, `mutation10`, `mutation11`, `mutation12`, `mutation13`, `mutation14`, `mutation15`, `mutation16`, `mutation17`, `mutation18`, `mutation19`, `mutation20`. Community mutation leads: `community1`, `community2`, `community3`, `community4`, `community5`, `community6`. Additional newer/ported IDs: `rocketdude`, `tankrun`, `l4d1coop`, `l4d1vs`, `l4d1survival`. Legacy team-mode leads: `teamversus`, `teamscavenge`; old/prototype leads: `holdout`, `dash`, `shootzones`, `gunbrain`, `right2live`. Total 42 ID leads, not all confirmed enabled or playable in present release. Validate mission metadata and supported map/mode combinations. Realism Versus noted as mutation12, Versus Survival mutation15; don't pass guessed friendly aliases. [Publisher Extended Mutation System](https://www.l4d.com/blog/post.php?id=9915) documents authored mutations and script-driven rules. `sv_gametypes` eligibility list differs from actual `mp_gamemode` chosen by game/lobby/script; default report coop is dev-only/replicated. Native coop normally 4 humans and standard Versus 8; mode and human/bot/team/reserved/visible/engine slots must be reconciled, not a single integer. Extensions can change capacity but cannot invent working client compatibility.

`map` versus `changelevel` versus `changelevel2`, chapter progression, safe-room inventory/health, final scores, map rotation, mission sequence and voting require session tests with clients. Current campaign state, round state, reservation and temporary player items are not durable saved worlds. No native full-session resume, checkpoint restoration or saveworld interface established. Preserve appropriate durable configuration/bans/logs/add-ons/plugin database independently; personal Steam achievements/profiles are external, optional community stats database not native. Hibernation is running-but-idle, not stopped or backed up. Warn players, drain after agreed safe boundary, verify process exit and startup separately. A crash/restart may lose the live run. Avoid forcibly rotating/switching an occupied map as background maintenance.

## 5. Custom content and native/community boundaries

[Valve Workshop dedicated-server announcement](https://store.steampowered.com/oldnews/9982?l=english) specifies `left4dead2/addons/workshop`; non-Workshop VPKs use `left4dead2/addons`. [Valve addon restrictions](https://store.steampowered.com/news/posts/?appids=550&enddate=1370565381&feed=steam_community_announcements) include mode-specific `cfg/addonconfig.cfg`; official competitive restrictions are separate from operator-controlled server policy. Match clients to map and addon versions; do not imply automatic client download for all custom assets. Record Workshop IDs/collections, revisions, files, load precedence, duplicate dependencies/conflicts, digest, client expectations, moderation, and authorized acquisition; preserve external bytes on authorized host only. Distinguish VPK assets, VScript/Squirrel executable behavior (including DirectorOptions), native .dll/.so loader extensions, compiled .smx plugins, game package and server-generated data. Mod/extension code is trusted execution, not simply cosmetic data. Do not bypass Valve official rules or VAC. Confirm consistency/pure policy, signatures/whitelists, client variant and compatibility before applying changes.

## 6. Optional Metamod:Source and SourceMod

[Metamod stable source pin](https://github.com/alliedmodders/metamod-source/tree/a78d0292e9682f2821ae6fea95760f83260f0e9b), [SourceMod stable downloads](https://www.sourcemod.net/downloads.php?branch=stable) (1.12.0.7267 Dec 16), [stable source pin](https://github.com/alliedmodders/sourcemod/tree/a691828de46308ed6abfb55f8726a5a16ec3c842), [AlliedModders installation](https://wiki.alliedmods.net/Installing_SourceMod). Stable 1.12 branches, not interchangeable with dev releases. Loader first, then SourceMod, plugins/gamedata/extensions. Verify architecture, OS, game SDK ABI, loader chain, `meta version`, `meta list`, `sm version`, `sm plugins list`, `sm exts list`, error logs and game readiness after patch. No adoption or compatibility claim. Server cfg, addon loader, plugin data/configs/translations/logs, extensions/gamedata, admin identity stores and databases are distinct. `addons/sourcemod/configs/core.cfg` and `cfg/sourcemod/sourcemod.cfg` pinned source evidence:
| core.cfg active top-level key | Reported source value |
| --- | --- |
| `Logging` | `on` |
| `LogMode` | `daily` |
| `ServerLang` | `en` |
| `PublicChatTrigger` | `!` |
| `SilentChatTrigger` | `/` |
| `SilentFailSuppress` | `no` |
| `PassInfoVar` | `_password` |
| `AllowClLanguageVar` | `On` |
| `DisableAutoUpdate` | `no` |
| `ForceRestartAfterUpdate` | `no` |
| `AutoUpdateURL` | `http://update.sourcemod.net/update/` |
| `DebugSpew` | `no` |
| `SteamAuthstringValidation` | `yes` |
| `BlockBadPlugins` | `yes` |
| `SlowScriptTimeout` | `8` |
| `FollowCSGOServerGuidelines` | `yes` |
| `JITMetadata` | `default` |

17 active keys; auto-update URL is source evidence, not authorization to fetch; `DisableAutoUpdate=no` and `ForceRestartAfterUpdate=no` explicitly distinguish gamedata updates from restart. Inspect/download provenance and operator permissions separately.
| sourcemod.cfg active ConVar | Reported source value |
| --- | --- |
| `sm_show_activity` | `13` |
| `sm_menu_sounds` | `1` |
| `sm_vote_delay` | `30` |
| `sm_datetime_format` | `"%m/%d/%Y - %H:%M:%S"` |
| `sm_immunity_mode` | `1` |
| `sm_time_adjustment` | `0` |
| `sm_flood_time` | `0.75` |
| `sm_reserve_type` | `0` |
| `sm_reserved_slots` | `0` |
| `sm_hide_slots` | `0` |
| `sm_chat_mode` | `1` |
| `sm_timeleft_interval` | `0` |
| `sm_trigger_show` | `0` |
| `sm_vote_progress_hintbox` | `0` |
| `sm_vote_progress_chat` | `0` |
| `sm_vote_progress_console` | `0` |
| `sm_vote_progress_client_console` | `0` |

17 active entries; per-plugin cfgs can be generated and reapplied per map. `admins_simple.ini`, nested `admins.cfg`, `admin_groups.cfg`, `admin_overrides.cfg`, `admin_levels.cfg`, `databases.cfg` have separate parser/data roles. SteamID/IP/name identity and optional password, group inheritance/immunity and command overrides; validate identity and least-privilege rather than copying root credentials. `databases.cfg` profiles include default (MySQL example), storage-local (SQLite sourcemod-local), clientprefs (SQLite clientprefs-sqlite); actual DSNs/migrations are plugin-specific, not required native database. Preserve DB consistency and privacy. Root and generic flags are not PSMS roles.

| Admin permission label | Source flag |
| --- | --- |
| `reservation` | `a` |
| `generic` | `b` |
| `kick` | `c` |
| `ban` | `d` |
| `unban` | `e` |
| `slay` | `f` |
| `changemap` | `g` |
| `cvars` | `h` |
| `config` | `i` |
| `chat` | `j` |
| `vote` | `k` |
| `password` | `l` |
| `rcon` | `m` |
| `cheats` | `n` |
| `custom1` | `o` |
| `custom2` | `p` |
| `custom3` | `q` |
| `custom4` | `r` |
| `custom5` | `s` |
| `custom6` | `t` |
| `root` | `z` |

21 mappings. `sm_cvar` has protected/password and cheat flag constraints; not a way around authorization. `@all` and other target selectors can target many players; use resolved actor/SteamID/userid and preview/review high-impact commands. `sm_warmode_on/off` changes plugin load/lock state with a known safe subset; off unlocks/refreshes, not a generic maintenance mode. Avoid arbitrary raw console access for moderators.

### 6.1 Stable SourceMod declarations

58 shipped source plugin files (root and one subdirectory level) were inspected for literal registration macros. 132 unique names (60 RegAdminCmd, 13 RegConsoleCmd, 2 RegServerCmd = 75 commands; 57 CreateConVar). This is not full runtime reflection: extensions, generated/dynamic aliases, dependent games and plugins can add/restrict them. Grouped exact declarations below, no evidence of access unless runtime/profile proves it:
| Source file | Admin commands | Console commands | Server commands | ConVars |
| --- | --- | --- | --- | --- |
| `plugins/adminhelp.sp` | — | `sm_help`, `sm_searchcmd` | — | — |
| `plugins/adminmenu.sp` | `sm_admin` | — | — | — |
| `plugins/antiflood.sp` | — | — | — | `sm_flood_time` |
| `plugins/basebans.sp` | `sm_ban`, `sm_unban`, `sm_addban`, `sm_banip` | `sm_abortban` | — | — |
| `plugins/basechat.sp` | `sm_say`, `sm_csay`, `sm_hsay`, `sm_dsay`, `sm_tsay`, `sm_chat`, `sm_psay`, `sm_msay` | — | — | `sm_chat_mode` |
| `plugins/basecomm.sp` | `sm_mute`, `sm_gag`, `sm_silence`, `sm_unmute`, `sm_ungag`, `sm_unsilence` | — | — | `sm_deadtalk` |
| `plugins/basecommands.sp` | `sm_kick`, `sm_map`, `sm_rcon`, `sm_cvar`, `sm_resetcvar`, `sm_execcfg`, `sm_who`, `sm_reloadadmins`, `sm_cancelvote` | `sm_revote` | — | — |
| `plugins/basetriggers.sp` | — | `nextmap`, `timeleft`, `motd`, `ff` | — | `sm_trigger_show`, `sm_timeleft_interval` |
| `plugins/basevotes.sp` | `sm_votemap`, `sm_votekick`, `sm_voteban`, `sm_vote` | — | — | `sm_vote_map`, `sm_vote_kick`, `sm_vote_ban`, `sm_voteban_time` |
| `plugins/clientprefs.sp` | — | `sm_cookies`, `sm_settings` | — | — |
| `plugins/funcommands.sp` | `sm_beacon`, `sm_timebomb`, `sm_burn`, `sm_firebomb`, `sm_freeze`, `sm_freezebomb`, `sm_gravity`, `sm_blind`, `sm_noclip`, `sm_drug` | — | — | `sm_beacon_radius`, `sm_timebomb_ticks`, `sm_timebomb_radius`, `sm_timebomb_mode`, `sm_burn_duration`, `sm_firebomb_ticks`, `sm_firebomb_radius`, `sm_firebomb_mode`, `sm_freeze_duration`, `sm_freezebomb_ticks`, `sm_freezebomb_radius`, `sm_freezebomb_mode` |
| `plugins/funvotes.sp` | `sm_votegravity`, `sm_voteburn`, `sm_voteslay`, `sm_votealltalk`, `sm_voteff` | — | — | `sm_vote_gravity`, `sm_vote_burn`, `sm_vote_slay`, `sm_vote_alltalk`, `sm_vote_ff` |
| `plugins/mapchooser.sp` | `sm_mapvote`, `sm_setnextmap` | — | — | `sm_mapvote_endvote`, `sm_mapvote_start`, `sm_mapvote_startround`, `sm_mapvote_startfrags`, `sm_extendmap_timestep`, `sm_extendmap_roundstep`, `sm_extendmap_fragstep`, `sm_mapvote_exclude`, `sm_mapvote_include`, `sm_mapvote_persistentmaps`, `sm_mapvote_novote`, `sm_mapvote_extend`, `sm_mapvote_dontchange`, `sm_mapvote_voteduration`, `sm_mapvote_runoff`, `sm_mapvote_runoffpercent` |
| `plugins/nextmap.sp` | `sm_maphistory` | `listmaps` | — | — |
| `plugins/nominations.sp` | `sm_nominate_addmap` | `sm_nominate` | — | `sm_nominate_excludeold`, `sm_nominate_excludecurrent`, `sm_nominate_maxfound` |
| `plugins/playercommands.sp` | `sm_slap`, `sm_slay`, `sm_rename` | — | — | — |
| `plugins/randomcycle.sp` | — | — | — | `sm_randomcycle_exclude` |
| `plugins/reservedslots.sp` | — | — | — | `sm_reserved_slots`, `sm_hide_slots`, `sm_reserve_type`, `sm_reserve_maxadmins`, `sm_reserve_kicktype` |
| `plugins/rockthevote.sp` | — | `sm_rtv` | — | `sm_rtv_needed`, `sm_rtv_minplayers`, `sm_rtv_initialdelay`, `sm_rtv_interval`, `sm_rtv_changetime`, `sm_rtv_postvoteaction` |
| `plugins/sounds.sp` | `sm_play` | — | — | — |
| `plugins/sql-admin-manager.sp` | `sm_sql_addadmin`, `sm_sql_deladmin`, `sm_sql_addgroup`, `sm_sql_delgroup`, `sm_sql_setadmingroups` | — | `sm_create_adm_tables`, `sm_update_adm_tables` | — |


## 7. Other conditional extensions and competitive profiles

[Left4DHooks Direct source pin](https://github.com/SilvDev/Left4DHooks/tree/7672bdefc4e03a693ae7fdc06e470df41b4cc069) (community version 1.175, November 5) exposes L4D1/L4D2-specific hooks/natives, not built-in server features; requires SDKTools/SDKHooks/DHooks and matching gamedata/build/OS. Some forwards are OS-dependent. Literal include declaration scan: 574 names, 313 natives + 261 forwards; stock/multiline/conditional declaration coverage not guaranteed. Names below are API leads, not operator commands or selected integrations.
#### native (313)

- `AnimHookEnable`, `AnimHookDisable`, `AnimGetActivity`, `AnimGetFromActivity`, `L4D_HookEntityInput`, `L4D_UnhookEntityInput`, `L4D_PrecacheParticle`, `L4D_RemoveEntityDelay`, `L4D_GetPointer`, `L4D_GetClientFromAddress`, `L4D_GetEntityFromAddress`, `L4D_ReadMemoryString`
- `L4D_WriteMemoryString`, `L4D_GetServerOS`, `Left4DHooks_Version`, `L4D_HasMapStarted`, `L4D2_GetScriptScope`, `L4D2_GetVScriptEntity`, `L4D2_ExecVScriptCode`, `L4D2_GetVScriptOutput`, `L4D_GetGameModeType`, `L4D_Deafen`, `L4D_GetTempHealth`, `L4D_SetTempHealth`
- `L4D_GetReserveAmmo`, `L4D_SetReserveAmmo`, `L4D_PlayMusic`, `L4D_StopMusic`, `L4D_Dissolve`, `L4D_OnITExpired`, `L4D_EstimateFallingDamage`, `L4D_GetEntityWorldSpaceCenter`, `L4D_GetMass`, `L4D_SetMass`, `L4D_AngularVelocity`, `L4D_GetRandomPZSpawnPosition`
- `L4D_GetNearestNavArea`, `L4D_GetLastKnownArea`, `L4D_IsTouchingTrigger`, `L4D_FindEntityByClassnameNearest`, `L4D_FindEntityByClassnameWithin`, `L4D_FindByClassnameTargetname`, `L4D2_GetFirstSpawnClass`, `L4D2_SetFirstSpawnClass`, `L4D2_GetFurthestSurvivorFlow`, `L4D_FindRandomSpot`, `L4D2_IsVisibleToPlayer`, `L4D_IsPotentiallyVisibleToTeam`
- `L4D_IsPotentiallyVisible`, `L4D_IsCompletelyVisibleToTeam`, `L4D_IsCompletelyVisible`, `L4D_GetClusterForOrigin`, `L4D_GetPVSForCluster`, `L4D_CheckOriginInPVS`, `L4D2_GetSpecialInfectedDominatingMe`, `L4D_WarpToValidPositionIfStuck`, `L4D_HasAnySurvivorLeftSafeArea`, `L4D_IsAnySurvivorInStartArea`, `L4D_IsAnySurvivorInCheckpoint`, `L4D_AreAllSurvivorsInFinaleArea`
- `L4D_IsInFirstCheckpoint`, `L4D_IsInLastCheckpoint`, `L4D_IsPositionInFirstCheckpoint`, `L4D_IsPositionInLastCheckpoint`, `L4D_GetCheckpointFirst`, `L4D_GetCheckpointLast`, `L4D2_IsReachable`, `L4D2_NavAreaTravelDistance`, `L4D2_NavAreaBuildPath`, `L4D2_CommandABot`, `L4D2_RushVictim`, `L4D2_StartAssault`
- `L4D_HasPlayerControlledZombies`, `L4D_DetonateProjectile`, `L4D_TankRockPrj`, `L4D_PipeBombPrj`, `L4D_MolotovPrj`, `L4D2_VomitJarPrj`, `L4D2_GrenadeLauncherPrj`, `L4D2_SpitterPrj`, `L4D2_UseAdrenaline`, `L4D_RespawnPlayer`, `L4D_SetHumanSpec`, `L4D_TakeOverBot`
- `L4D_CanBecomeGhost`, `L4D_SetBecomeGhostAt`, `L4D_GoAwayFromKeyboard`, `L4D2_AreWanderersAllowed`, `L4D_IsFinaleEscapeInProgress`, `L4D2_GetCurrentFinaleStage`, `L4D2_ForceNextStage`, `L4D2_GetSurvivalStartTime`, `L4D2_SetSurvivalStartTime`, `L4D_ForceVersusStart`, `L4D_ForceSurvivalStart`, `L4D2_ForceScavengeStart`
- `L4D2_IsTankInPlay`, `L4D2_DefibByDeadBody`, `L4D2_GetDirectorScriptScope`, `L4D2_GetScriptValueInt`, `L4D2_GetScriptValueFloat`, `L4D2_HasConfigurableDifficultySetting`, `L4D2_GetSurvivorSetMap`, `L4D2_GetSurvivorSetMod`, `L4D2_IsGenericCooperativeMode`, `L4D_IsCoopMode`, `L4D2_IsRealismMode`, `L4D_IsSurvivalMode`
- `L4D2_IsScavengeMode`, `L4D_IsVersusMode`, `L4D2_VScriptWrapper_GetMapNumber`, `L4D2_VScriptWrapper_HasEverBeenInjured`, `L4D2_VScriptWrapper_GetAliveDuration`, `L4D2_VScriptWrapper_IsDead`, `L4D2_VScriptWrapper_IsDying`, `L4D2_VScriptWrapper_UseAdrenaline`, `L4D2_VScriptWrapper_ReviveByDefib`, `L4D2_VScriptWrapper_ReviveFromIncap`, `L4D2_VScriptWrapper_GetSenseFlags`, `L4D2_VScriptWrapper_NavAreaBuildPath`
- `L4D2_VScriptWrapper_NavAreaTravelDistance`, `L4D_ScavengeBeginRoundSetupTime`, `L4D2_SpawnAllScavengeItems`, `L4D_ResetMobTimer`, `L4D_GetPlayerSpawnTime`, `L4D_SetPlayerSpawnTime`, `L4D_RestartScenarioFromVote`, `L4D_GetVersusMaxCompletionScore`, `L4D_SetVersusMaxCompletionScore`, `L4D_GetTeamScore`, `L4D_SetCampaignScores`, `L4D_IsFirstMapInScenario`
- `L4D_IsMissionFinalMap`, `L4D_NotifyNetworkStateChanged`, `L4D_StaggerPlayer`, `L4D2_SendInRescueVehicle`, `L4D2_ChangeFinaleStage`, `L4D_ReplaceTank`, `L4D2_SpawnTank`, `L4D2_SpawnSpecial`, `L4D2_SpawnWitch`, `L4D2_SpawnWitchBride`, `L4D_LobbyUnreserve`, `L4D_LobbyIsReserved`
- `L4D_GetLobbyReservation`, `L4D_SetLobbyReservation`, `L4D_SetPlayerIntensity`, `L4D_GetCampaignScores`, `L4D_GetMobSpawnTimerRemaining`, `L4D_GetMobSpawnTimerDuration`, `L4D2_GetTankCount`, `L4D2_GetWitchCount`, `L4D_GetCurrentChapter`, `L4D_GetMaxChapters`, `L4D_IsInIntro`, `L4D_GetAllNavAreas`
- `L4D_GetNavAreaID`, `L4D_GetNavAreaByID`, `L4D_GetNavAreaPos`, `L4D_GetNavAreaCenter`, `L4D_GetNavAreaSize`, `L4D_NavArea_GetCorner`, `L4D_NavArea_GetZ`, `L4D_NavArea_GetAdjacentCount`, `L4D_NavArea_GetAdjacentAreas`, `L4D_NavArea_ConnectTo`, `L4D_NavArea_IsConnected`, `L4D_NavArea_IsBlocked`
- `L4D_NavArea_GetElevator`, `L4D_NavArea_GetLadder`, `L4D_GetNavArea_AttributeFlags`, `L4D_SetNavArea_AttributeFlags`, `L4D_GetNavArea_SpawnAttributes`, `L4D_SetNavArea_SpawnAttributes`, `L4D2_GetVersusCampaignScores`, `L4D2_SetVersusCampaignScores`, `L4D2_GetVersusTankFlowPercent`, `L4D2_SetVersusTankFlowPercent`, `L4D2_GetVersusWitchFlowPercent`, `L4D2_SetVersusWitchFlowPercent`
- `L4D2_CTimerReset`, `L4D2_CTimerStart`, `L4D2_CTimerInvalidate`, `L4D2_CTimerHasStarted`, `L4D2_CTimerIsElapsed`, `L4D2_CTimerGetElapsedTime`, `L4D2_CTimerGetRemainingTime`, `L4D2_CTimerGetCountdownDuration`, `L4D2_ITimerStart`, `L4D2_ITimerInvalidate`, `L4D2_ITimerHasStarted`, `L4D2_ITimerGetElapsedTime`
- `L4D_GetWeaponID`, `L4D2_IsValidWeapon`, `L4D2_GetIntWeaponAttribute`, `L4D2_GetFloatWeaponAttribute`, `L4D2_SetIntWeaponAttribute`, `L4D2_SetFloatWeaponAttribute`, `L4D2_GetMeleeWeaponIndex`, `L4D2_GetIntMeleeAttribute`, `L4D2_GetFloatMeleeAttribute`, `L4D2_GetBoolMeleeAttribute`, `L4D2_SetIntMeleeAttribute`, `L4D2_SetFloatMeleeAttribute`
- `L4D2_SetBoolMeleeAttribute`, `L4D2Direct_GetTankCount`, `L4D2Direct_GetPendingMobCount`, `L4D2Direct_SetPendingMobCount`, `L4D2Direct_GetMobSpawnTimer`, `L4D2Direct_GetSIClassDeathTimer`, `L4D2Direct_GetSIClassSpawnTimer`, `L4D2Direct_GetTankPassedCount`, `L4D2Direct_SetTankPassedCount`, `L4D2Direct_GetVSCampaignScore`, `L4D2Direct_SetVSCampaignScore`, `L4D2Direct_GetVSTankFlowPercent`
- `L4D2Direct_SetVSTankFlowPercent`, `L4D2Direct_GetVSTankToSpawnThisRound`, `L4D2Direct_SetVSTankToSpawnThisRound`, `L4D2Direct_GetVSWitchFlowPercent`, `L4D2Direct_SetVSWitchFlowPercent`, `L4D2Direct_GetVSWitchToSpawnThisRound`, `L4D2Direct_SetVSWitchToSpawnThisRound`, `L4D2Direct_GetVSStartTimer`, `L4D2Direct_GetScavengeRoundSetupTimer`, `L4D2Direct_GetScavengeOvertimeGraceTimer`, `L4D2Direct_GetMapMaxFlowDistance`, `L4D2Direct_GetSpawnTimer`
- `L4D2Direct_GetInvulnerabilityTimer`, `L4D2Direct_GetTankTickets`, `L4D2Direct_SetTankTickets`, `L4D2Direct_GetShovePenalty`, `L4D2Direct_SetShovePenalty`, `L4D2Direct_GetNextShoveTime`, `L4D2Direct_SetNextShoveTime`, `L4D2Direct_GetPreIncapHealth`, `L4D2Direct_SetPreIncapHealth`, `L4D2Direct_GetPreIncapHealthBuffer`, `L4D2Direct_SetPreIncapHealthBuffer`, `L4D2Direct_GetInfernoMaxFlames`
- `L4D2Direct_SetInfernoMaxFlames`, `L4D2Direct_GetScriptedEventManager`, `L4D2Direct_GetTerrorNavArea`, `L4D2Direct_GetTerrorNavAreaFlow`, `L4D2Direct_TryOfferingTankBot`, `L4D2Direct_AddSurvivorBot`, `L4D2Direct_GetFlowDistance`, `L4D2Direct_DoAnimationEvent`, `L4DDirect_GetSurvivorHealthBonus`, `L4DDirect_SetSurvivorHealthBonus`, `L4DDirect_RecomputeTeamScores`, `CTimer_Reset`
- `CTimer_Start`, `CTimer_Invalidate`, `CTimer_HasStarted`, `CTimer_IsElapsed`, `CTimer_GetElapsedTime`, `CTimer_GetRemainingTime`, `CTimer_GetCountdownDuration`, `ITimer_Reset`, `ITimer_Start`, `ITimer_Invalidate`, `ITimer_HasStarted`, `ITimer_GetElapsedTime`
- `CTimer_GetDuration`, `CTimer_SetDuration`, `CTimer_GetTimestamp`, `CTimer_SetTimestamp`, `ITimer_GetTimestamp`, `ITimer_SetTimestamp`, `L4D_CTerrorPlayer_OnVomitedUpon`, `L4D2_CTerrorPlayer_OnHitByVomitJar`, `L4D2_Infected_OnHitByVomitJar`, `L4D2_CTerrorPlayer_Fling`, `L4D_CancelStagger`, `L4D_FindUseEntity`
- `L4D_ForceHunterVictim`, `L4D_ForceSmokerVictim`, `L4D2_ForceJockeyVictim`, `L4D2_Charger_ThrowImpactedSurvivor`, `L4D2_Charger_StartCarryingVictim`, `L4D2_Charger_PummelVictim`, `L4D2_Charger_EndPummel`, `L4D2_Charger_EndCarry`, `L4D2_Jockey_EndRide`, `L4D_Hunter_ReleaseVictim`, `L4D_Smoker_ReleaseVictim`, `L4D_CreateRescuableSurvivors`
- `L4D_StopBeingRevived`, `L4D_ReviveSurvivor`, `L4D2_GetVersusCompletionPlayer`, `L4D_GetHighestFlowSurvivor`, `L4D_GetInfectedFlowDistance`, `L4D_TakeOverZombieBot`, `L4D_ReplaceWithBot`, `L4D_CullZombie`, `L4D_CleanupPlayerState`, `L4D_SetClass`, `L4D_MaterializeFromGhost`, `L4D_BecomeGhost`
- `L4D_State_Transition`, `L4D2_SwapTeams`, `L4D2_AreTeamsFlipped`, `L4D_EndVersusModeRound`, `L4D2_StartRematchVote`, `L4D2_Rematch`, `L4D2_FullRestart`, `L4D2_HideVersusScoreboard`, `L4D2_HideScavengeScoreboard`, `L4D2_HideScoreboard`, `L4D_RegisterForbiddenTarget`, `L4D_UnRegisterForbiddenTarget`
- `L4D_IsEntitySaveable`

#### forward (261)

- `L4D_OnSpawnSpecial`, `L4D_OnSpawnSpecial_Post`, `L4D_OnSpawnSpecial_PostHandled`, `L4D_OnSpawnTank`, `L4D_OnSpawnTank_Post`, `L4D_OnSpawnTank_PostHandled`, `L4D_OnSpawnWitch`, `L4D_OnSpawnWitch_Post`, `L4D_OnSpawnWitch_PostHandled`, `L4D2_OnSpawnWitchBride`, `L4D2_OnSpawnWitchBride_Post`, `L4D2_OnSpawnWitchBride_PostHandled`
- `L4D_OnMobRushStart`, `L4D_OnMobRushStart_Post`, `L4D_OnMobRushStart_PostHandled`, `L4D_OnSpawnITMob`, `L4D_OnSpawnITMob_Post`, `L4D_OnSpawnITMob_PostHandled`, `L4D_OnSpawnMob`, `L4D_OnSpawnMob_Post`, `L4D_OnSpawnMob_PostHandled`, `L4D_OnWitchSetHarasser`, `L4D_OnEnterStasis`, `L4D_OnLeaveStasis`
- `L4D_OnEnterGhostStatePre`, `L4D_OnEnterGhostState`, `L4D_OnEnterGhostState_PostHandled`, `L4D_OnTakeOverBot`, `L4D_OnTakeOverBot_Post`, `L4D_OnTakeOverBot_PostHandled`, `L4D_OnSetClass`, `L4D_OnSetClass_Post`, `L4D_OnMaterializeFromGhostPre`, `L4D_OnMaterializeFromGhost`, `L4D_OnMaterializeFromGhost_PostHandled`, `L4D_OnFinishIntro`
- `L4D_OnIsTeamFull`, `L4D_OnClearTeamScores`, `L4D_OnSetCampaignScores`, `L4D_OnSetCampaignScores_Post`, `L4D_OnRecalculateVersusScore`, `L4D_OnRecalculateVersusScore_Post`, `L4D_OnFirstSurvivorLeftSafeArea`, `L4D_OnFirstSurvivorLeftSafeArea_Post`, `L4D_OnFirstSurvivorLeftSafeArea_PostHandled`, `L4D_OnForceSurvivorPositions_Pre`, `L4D_OnForceSurvivorPositions`, `L4D_OnReleaseSurvivorPositions`
- `L4D_OnSpeakResponseConcept_Pre`, `L4D_OnSpeakResponseConcept_Post`, `L4D_OnGetCrouchTopSpeed`, `L4D_OnGetRunTopSpeed`, `L4D_OnGetWalkTopSpeed`, `L4D_OnGetScriptValueInt`, `L4D_OnGetScriptValueFloat`, `L4D_OnGetScriptValueString`, `L4D2_OnGetScriptValueVoid`, `L4D2_OnGetScriptValueInt`, `L4D2_OnGetScriptValueFloat`, `L4D2_OnGetScriptValueVector`
- `L4D_OnHasConfigurableDifficulty`, `L4D_OnHasConfigurableDifficulty_Post`, `L4D_OnGetSurvivorSet`, `L4D_OnFastGetSurvivorSet`, `L4D_OnGetMissionVSBossSpawning`, `L4D_OnGetMissionVSBossSpawning_Post`, `L4D_OnGetMissionVSBossSpawning_PostHandled`, `L4D_OnReplaceTank`, `L4D_TankClaw_DoSwing_Pre`, `L4D_TankClaw_DoSwing_Post`, `L4D_TankClaw_GroundPound_Pre`, `L4D_TankClaw_GroundPound_Post`
- `L4D_TankClaw_OnPlayerHit_Pre`, `L4D_TankClaw_OnPlayerHit_Post`, `L4D_TankClaw_OnPlayerHit_PostHandled`, `L4D_TankRock_OnDetonate`, `L4D_TankRock_OnRelease`, `L4D_TankRock_OnRelease_Post`, `L4D_TankRock_BounceTouch`, `L4D_TankRock_BounceTouch_Post`, `L4D_TankRock_BounceTouch_PostHandled`, `L4D_OnTryOfferingTankBot`, `L4D_OnTryOfferingTankBot_Post`, `L4D_OnTryOfferingTankBot_PostHandled`
- `L4D_OnCThrowActivate`, `L4D_OnCThrowActivate_Post`, `L4D_OnCThrowActivate_PostHandled`, `L4D2_OnSelectTankAttackPre`, `L4D2_OnSelectTankAttack`, `L4D_OnStartMeleeSwing`, `L4D_OnStartMeleeSwing_Post`, `L4D_OnStartMeleeSwing_PostHandled`, `L4D2_MeleeGetDamageForVictim`, `L4D_OnDoAnimationEvent`, `L4D_OnDoAnimationEvent_Post`, `L4D_OnDoAnimationEvent_PostHandled`
- `L4D2_OnSendInRescueVehicle`, `L4D_OnCreateRescuableSurvivors`, `L4D2_OnChangeFinaleStage`, `L4D2_OnChangeFinaleStage_Post`, `L4D2_OnChangeFinaleStage_PostHandled`, `L4D2_OnEndVersusModeRound`, `L4D2_OnEndVersusModeRound_Post`, `L4D2_OnEndVersusModeRound_PostHandled`, `L4D_OnLedgeGrabbed`, `L4D_OnLedgeGrabbed_Post`, `L4D_OnLedgeGrabbed_PostHandled`, `L4D2_OnRevived`
- `L4D_OnSwingStart`, `L4D_OnShovedBySurvivor`, `L4D_OnShovedBySurvivor_Post`, `L4D_OnShovedBySurvivor_PostHandled`, `L4D2_OnEntityShoved`, `L4D2_OnEntityShoved_Post`, `L4D2_OnEntityShoved_PostHandled`, `L4D2_OnStagger`, `L4D2_OnStagger_Post`, `L4D2_OnStagger_PostHandled`, `L4D_OnCancelStagger`, `L4D_OnCancelStagger_Post`
- `L4D_OnCancelStagger_PostHandled`, `L4D2_OnPlayerFling`, `L4D2_OnPlayerFling_Post`, `L4D2_OnPlayerFling_PostHandled`, `L4D_OnMotionControlledXY`, `L4D2_OnPounceOrLeapStumble`, `L4D2_OnPounceOrLeapStumble_Post`, `L4D2_OnPounceOrLeapStumble_PostHandled`, `L4D_OnKnockedDown`, `L4D_OnKnockedDown_Post`, `L4D_OnKnockedDown_PostHandled`, `L4D2_OnThrowImpactedSurvivor`
- `L4D2_OnThrowImpactedSurvivor_Post`, `L4D2_OnThrowImpactedSurvivor_PostHandled`, `L4D_OnFatalFalling`, `L4D_OnFalling`, `L4D_OnPlayerCough`, `L4D_OnPlayerCough_Post`, `L4D_OnPlayerCough_PostHandled`, `L4D_OnIncapacitated`, `L4D_OnIncapacitated_Post`, `L4D_OnIncapacitated_PostHandled`, `L4D_OnDeathDroppedWeapons`, `L4D2_OnSpitSpread`
- `L4D_PlayerExtinguish`, `L4D2_OnUseHealingItems`, `L4D2_OnFindScavengeItem`, `L4D2_OnChooseVictim_Pre`, `L4D2_OnChooseVictim`, `L4D_OnPouncedOnSurvivor`, `L4D_OnPouncedOnSurvivor_Post`, `L4D_OnPouncedOnSurvivor_PostHandled`, `L4D_OnGrabWithTongue`, `L4D_OnGrabWithTongue_Post`, `L4D_OnGrabWithTongue_PostHandled`, `L4D2_OnJockeyRide`
- `L4D2_OnJockeyRide_Post`, `L4D2_OnJockeyRide_PostHandled`, `L4D2_OnSlammedSurvivor`, `L4D2_OnSlammedSurvivor_Post`, `L4D2_OnSlammedSurvivor_PostHandled`, `L4D2_OnStartCarryingVictim`, `L4D2_OnStartCarryingVictim_Post`, `L4D2_OnStartCarryingVictim_PostHandled`, `L4D2_OnChargerImpact`, `L4D2_OnPummelVictim`, `L4D2_OnPummelVictim_Post`, `L4D2_OnPummelVictim_PostHandled`
- `L4D2_OnDominatedBySpecialInfected`, `L4D_OnVomitedUpon`, `L4D_OnVomitedUpon_Post`, `L4D_OnVomitedUpon_PostHandled`, `L4D2_OnHitByVomitJar`, `L4D2_OnHitByVomitJar_Post`, `L4D2_OnHitByVomitJar_PostHandled`, `L4D2_Infected_HitByVomitJar`, `L4D2_Infected_HitByVomitJar_Post`, `L4D2_Infected_HitByVomitJar_PostHandled`, `L4D_ActivateAbility_Smoker`, `L4D_ActivateAbility_Smoker_Post`
- `L4D_ActivateAbility_Smoker_PostHandled`, `L4D_ActivateAbility_Boomer`, `L4D_ActivateAbility_Boomer_Post`, `L4D_ActivateAbility_Boomer_PostHandled`, `L4D_ActivateAbility_Hunter`, `L4D_ActivateAbility_Hunter_Post`, `L4D_ActivateAbility_Hunter_PostHandled`, `L4D2_ActivateAbility_Jockey`, `L4D2_ActivateAbility_Jockey_Post`, `L4D2_ActivateAbility_Jockey_PostHandled`, `L4D2_ActivateAbility_Spitter`, `L4D2_ActivateAbility_Spitter_Post`
- `L4D2_ActivateAbility_Spitter_PostHandled`, `L4D2_ActivateAbility_Charger`, `L4D2_ActivateAbility_Charger_Post`, `L4D2_ActivateAbility_Charger_PostHandled`, `L4D_MolotovProjectile_Pre`, `L4D_MolotovProjectile_Post`, `L4D_MolotovProjectile_PostHandled`, `L4D_PipeBombProjectile_Pre`, `L4D_PipeBombProjectile_Post`, `L4D_PipeBombProjectile_PostHandled`, `L4D2_VomitJarProjectile_Pre`, `L4D2_VomitJarProjectile_Post`
- `L4D2_VomitJarProjectile_PostHandled`, `L4D2_GrenadeLauncherProjectile_Pre`, `L4D2_GrenadeLauncherProjectile_Post`, `L4D2_GrenadeLauncherProjectile_PostHandled`, `L4D_Molotov_Detonate`, `L4D_Molotov_Detonate_Post`, `L4D_Molotov_Detonate_PostHandled`, `L4D_PipeBomb_Detonate`, `L4D_PipeBomb_Detonate_Post`, `L4D_PipeBomb_Detonate_PostHandled`, `L4D2_VomitJar_Detonate`, `L4D2_VomitJar_Detonate_Post`
- `L4D2_VomitJar_Detonate_PostHandled`, `L4D2_GrenadeLauncher_Detonate`, `L4D2_GrenadeLauncher_Detonate_Post`, `L4D2_GrenadeLauncher_Detonate_PostHandled`, `L4D2_CInsectSwarm_CanHarm`, `L4D2_CInsectSwarm_CanHarm_Post`, `L4D2_CInsectSwarm_CanHarm_PostHandled`, `L4D_CBreakableProp_Break`, `L4D1_FirstAidKit_StartHealing`, `L4D1_FirstAidKit_StartHealing_Post`, `L4D1_FirstAidKit_StartHealing_PostHandled`, `L4D2_OnStartUseAction`
- `L4D2_OnStartUseAction_Post`, `L4D2_OnStartUseAction_PostHandled`, `L4D2_BackpackItem_StartAction`, `L4D2_BackpackItem_StartAction_Post`, `L4D2_BackpackItem_StartAction_PostHandled`, `L4D2_CGasCan_EventKilled`, `L4D2_CGasCan_EventKilled_Post`, `L4D2_CGasCan_EventKilled_PostHandled`, `L4D2_CGasCan_ShouldStartAction`, `L4D2_CGasCan_ShouldStartAction_Post`, `L4D2_CGasCan_ShouldStartAction_PostHandled`, `L4D2_CGasCan_ActionComplete`
- `L4D2_CGasCan_ActionComplete_Post`, `L4D2_CGasCan_ActionComplete_PostHandled`, `L4D_OnLeft4DHooks_OnMapStart`, `L4D_OnGameModeChange`, `L4D_OnServerHibernationUpdate`, `L4D1_OnSavingEntities`, `L4D1_OnSavingEntities_Post`, `L4D1_OnSavingEntities_PostHandled`, `L4D2_OnSavingEntities`, `L4D2_OnSavingEntities_Post`, `L4D2_OnSavingEntities_PostHandled`, `L4D2_OnTransitionRestore`
- `L4D2_OnTransitionRestore_Post`, `L4D2_OnTransitionRestore_PostHandled`, `L4D2_OnRestoreTransitionedSurvivorBots`, `L4D2_OnRestoreTransitionedSurvivorBots_Post`, `L4D2_OnRestoreTransitionedSurvivorBots_PostHandled`, `L4D2_OnClientDisableAddons`, `L4D_OnInfectedShoved`, `L4D2_OnWaterMove`, `L4D_OnGetRandomPZSpawnPosition`

[L4DToolZ source pin](https://github.com/accelerator74/l4dtoolz/tree/662ff91cfb2fd64c49d82b9123124a6cabeadba1) reports `sv_maxplayers` (-1 native, 0–32 lead) and `sv_force_unreserved` lobby control. Forks differ; older `sv_removehumanlimit`/`sv_setmax` leads are not interchangeable. Lobby unreserve and human capacity are distinct; validate reserved slots, matchmaking, gameplay stability, clients, plugin versions and safety.
[Competitive Rework pin](https://github.com/SirPlease/L4D2-Competitive-Rework/tree/85139a242fafc913add3862c7066880b0ed9b991) README calls for SourceMod 1.12+, glibc >=2.35 on Linux, supports Windows. Nine documented profile families: ZoneMod 2.9.2b, ZoneMod Hunters, ZoneMod Retro, NeoMod 0.4a, NextMod 1.0.5, Promod Elite 1.1, Acemod Revamped 1.2, Equilibrium 3.0c, Apex 1.1.2. Specific match stack changes game limits, scripts, fairness/gameplay rules, lobby, and plugin state; not equivalent to vanilla. `mv_maxplayers` replaces compatibility `sv_maxplayers`, restored on unload; generalfixes/shared/protected plugin layers, guarded load and reverse-order unload, `confogl_off.cfg` ends with `pm_unload_plugins refresh`. Don't manually lock plugins or interrupt a live match. Pinned ZoneMod selected six files expose 269 distinct literal confogl_addcvar entries and 113 distinct literal sm plugins load names; other modes and scripts not exhaustively enumerated. Direct console commands outside these patterns remain additional.
#### `shared_cvars.cfg`

106 setting names: `sv_cheats`, `sv_consistency`, `sv_pure_kick_clients`, `sv_voiceenable`, `sv_log_onefile`, `sv_logbans`, `sv_allow_lobby_connect_only`, `vs_max_team_switches`, `versus_marker_num`, `l4d_ready_survivor_freeze`, `l4d_ready_delay`, `l4d_ready_enable_sound`, `l4d_ready_chuckle`, `l4d_ready_live_sound`, `coinflip_delay`, `teamflip_delay`, `confogl_boss_tank`, `confogl_boss_unprohibit`, `confogl_lock_boss_spawns`, `confogl_remove_escape_tank`, `confogl_disable_tank_hordes`, `confogl_block_punch_rock`, `confogl_blockinfectedbots`, `director_allow_infected_bots`, `confogl_reduce_finalespawnrange`, `confogl_remove_chainsaw`, `confogl_remove_defib`, `confogl_remove_grenade`, `confogl_remove_m60`, `confogl_remove_lasersight`, `confogl_remove_saferoomitems`, `confogl_remove_upg_explosive`, `confogl_remove_upg_incendiary`, `confogl_replace_cssweapons`, `director_cs_weapon_spawn_chance`, `confogl_replace_startkits`, `confogl_replace_finalekits`, `confogl_waterslowdown`, `confogl_enable_itemtracking`, `confogl_itemtracking_savespawns`, `confogl_itemtracking_mapspecific`, `confogl_pills_flow_min`, `confogl_pills_flow_max`, `confogl_pills_flow_separation`, `confogl_adrenaline_limit`, `confogl_pipebomb_limit`, `confogl_molotov_limit`, `confogl_vomitjar_limit`, `confogl_SM_enable`, `confogl_replace_tier2`, `confogl_replace_tier2_finale`, `confogl_replace_tier2_all`, `confogl_limit_tier2`, `confogl_limit_tier2_saferoom`, `director_vs_convert_pills`, `z_finale_spawn_safety_range`, `z_fallen_max_count`, `sv_infected_ceda_vomitjar_probability`, `sv_force_time_of_day`, `z_brawl_chance`, `z_female_boomer_spawn_chance`, `nav_lying_down_percent`, `z_must_wander`, `z_pushaway_force`, `z_gun_swing_vs_min_penalty`, `z_gun_swing_vs_max_penalty`, `z_leap_interval_post_incap`, `z_jockey_control_variance`, `z_exploding_shove_min`, `z_exploding_shove_max`, `gascan_spit_time`, `z_vomit_interval`, `sv_gameinstructor_disable`, `z_cough_cloud_radius`, `z_spit_interval`, `tongue_hit_delay`, `z_pounce_silence_range`, `versus_shove_jockey_fov_leaping`, `z_holiday_gift_drop_chance`, `z_door_pound_damage`, `z_pounce_door_damage`, `tongue_release_fatigue_penalty`, `z_gun_survivor_friend_push`, `z_respawn_interval`, `sb_max_team_melee_weapons`, `z_charge_warmup`, `charger_pz_claw_dmg`, `tongue_vertical_choke_height`, `survivor_ledge_grab_ground_check_time`, `boomer_exposed_time_tolerance`, `boomer_vomit_delay`, `hunter_pounce_ready_range`, `hunter_committed_attack_range`, `versus_tank_flow_team_variation`, `versus_boss_flow_max`, `versus_boss_flow_min`, `tank_stuck_time_suicide`, `tank_stuck_visibility_tolerance_suicide`, `tank_visibility_tolerance_suicide`, `director_tank_lottery_selection_time`, `z_frustration_spawn_delay`, `z_frustration_los_delay`, `tankcontrol_print_all`, `tank_ground_pound_duration`, `z_finale_spawn_tank_safety_range`, `stripper_cfg_path`.

#### `shared_settings.cfg`

148 setting names: `prop_moveaway_mass_thres`, `prop_touching_moveaway`, `prop_heavy_touching_move_above`, `sm_uncinfblock_enabled`, `sm_uncinfblock_flags`, `l4d2_ghost_warp_flag`, `l4d2_ghost_warp_delay`, `tank_punch_getup_scale`, `l4d2_rock_trace_unblock_flag`, `l4d2_rock_jockey_dismount`, `charger_dmg_incapped`, `l4d2_spit_spread_saferoom`, `l4d2_deathspit_trace_height`, `l4d2_spit_max_flames`, `l4d2_spit_water_collision`, `cssladders_enabled`, `cssladders_allow_m2`, `cssladders_allow_reload`, `cssladders_allow_shotgun_reload`, `cssladders_allow_switch`, `l4d_tank_props_glow`, `l4d2_tank_prop_glow_color`, `l4d2_tank_prop_glow_range`, `l4d2_tank_prop_glow_range_min`, `l4d2_tank_prop_glow_only`, `l4d2_tank_prop_glow_spectators`, `l4d2_tank_prop_dissapear_time`, `l4d2_tankrage_flowpercent`, `l4d2_tankrage_freezetime`, `sound_flags`, `engine_fix_flags`, `l4d_no_tank_rush`, `l4d_no_tank_rush_unfreeze_saferoom`, `l4d_no_tank_rush_unfreeze_ai`, `crc_global`, `infected_fire_immunity`, `bot_kick_delay`, `l4d2_replace_magnum_incap`, `sm_safeitemkill_saferooms`, `sm_safeitemkill_items`, `l4d_obey_boss_spawn_cvars`, `l4d_obey_boss_spawn_except_static`, `l4d_no_bash_kills`, `l4d_equalise_alarm_start_disabled`, `z_leap_interval_post_ledge_hang`, `z_tank_damage_slow_min_range`, `z_tank_damage_slow_max_range`, `l4d2_slowdown_gunfire_si`, `l4d2_slowdown_gunfire_tank`, `l4d2_slowdown_water_tank`, `l4d2_slowdown_water_survivors`, `l4d2_slowdown_water_survivors_during_tank`, `l4d2_slowdown_crouch_speed_mod`, `l4d_tankdamage_enabled`, `l4d_tank_painfade`, `l4d_tank_painfade_duration`, `l4d_tank_painfade_flags`, `l4d2_block_punch_rock`, `l4d2_block_jump_rock`, `tank_overhand_only`, `vs_tank_pound_damage`, `vs_tank_rock_damage`, `pickup_switch_flags`, `pickup_incap_flags`, `l4d2_car_alarm_settings`, `l4d2_car_alarm_touch_capped`, `gfc_hittable_override`, `gfc_hittable_rage_override`, `gfc_rock_override`, `gfc_rock_rage_override`, `gfc_spit_extra_time`, `gfc_common_extra_time`, `gfc_hunter_duration`, `gfc_jockey_duration`, `gfc_smoker_duration`, `gfc_charger_duration`, `gfc_long_charger_duration`, `gfc_charger_stagger_extra_time`, `gfc_charger_stagger_flags`, `gfc_common_zc_flags`, `gfc_spit_zc_flags`, `gfc_godframe_glows`, `gfc_ff_min_time`, `l4d_pills_hot`, `l4d_pills_hot_interval`, `l4d_pills_hot_increment`, `l4d_pills_hot_total`, `z_max_hunter_pounce_stagger_duration`, `l4d2_m2_hunter_penalty`, `l4d2_m2_jockey_penalty`, `l4d2_m2_smoker_penalty`, `l4d2_melee_damage_tank_nerf`, `l4d2_melee_damage_charger`, `l4d2_dominators`, `l4d2_spit_dmg`, `l4d2_spit_alternate_dmg`, `l4d2_spit_max_ticks`, `l4d2_spit_godframe_ticks`, `hc_gauntlet_finale_multiplier`, `hc_broken_forklift_standing_damage`, `hc_sflog_standing_damage`, `hc_bhlog_standing_damage`, `hc_handtruck_standing_damage`, `hc_car_standing_damage`, `hc_bumpercar_standing_damage`, `hc_forklift_standing_damage`, `hc_dumpster_standing_damage`, `hc_haybale_standing_damage`, `hc_baggage_standing_damage`, `hc_generator_trailer_standing_damage`, `hc_militia_rock_standing_damage`, `hc_sofa_chair_standing_damage`, `hc_atlas_ball_standing_damage`, `hc_ibeam_standing_damage`, `hc_diescraper_ball_standing_damage`, `hc_van_standing_damage`, `hc_incap_standard_damage`, `hc_disable_self_damage`, `hc_overhit_time`, `hc_unbreakable_forklifts`, `l4d2_disable_si_friendly_staggers`, `l4d2_block_infected_ff`, `l4d2_infected_ff_allow_tank`, `l4d2_undoff_enable`, `l4d2_undoff_blockzerodmg`, `l4d2_undoff_permdmgfrac`, `sm_unsilentjockey_interval`, `collision_tankrock_common`, `collision_smoker_common`, `collision_tankrock_incap`, `l4d2_shotgun_ff_multi`, `l4d2_shotgun_ff_min`, `l4d2_shotgun_ff_max`, `sm_allowed_lerp_changes`, `sm_lerp_change_spec`, `sm_readyup_lerp_changes`, `sm_min_lerp`, `sm_max_lerp`, `fix_pill_pass_reload`, `starting_item_flags`, `sm2_bonus_per_survivor_multiplier`, `sm2_permament_health_proportion`, `sm2_pills_hp_factor`, `sm2_pills_max_bonus`, `l4d2_tank_bypass_extra_flow`, `sgspread_ring1_bullets`, `sgspread_ring1_factor`, `sgspread_center_pellet`.

#### `confogl.cfg`

15 setting names: `mp_gamemode`, `z_difficulty`, `confogl_pills_limit`, `z_common_limit`, `z_ghost_delay_min`, `z_ghost_delay_max`, `z_mega_mob_size`, `z_mob_spawn_min_size`, `z_mob_spawn_max_size`, `z_mob_spawn_min_interval_normal`, `z_mob_spawn_max_interval_normal`, `z_pounce_damage`, `z_pounce_damage_interval`, `hunter_pz_claw_dmg`, `tongue_drag_damage_amount`.

#### `shared_plugins.cfg`

107 plugin names: `basebans.smx`, `basecommands.smx`, `basecomm.smx`, `admin-flatfile.smx`, `adminhelp.smx`, `adminmenu.smx`, `funcommands.smx`, `playercommands.smx`, `optional/l4d2_pickup.smx`, `optional/blockheatseekingchargers.smx`, `optional/blocktrolls.smx`, `optional/bossspawningfix.smx`, `optional/l4d2_block_bot_pills.smx`, `optional/coinflip.smx`, `optional/current.smx`, `optional/finalefix.smx`, `optional/l4d2_ghost_warp.smx`, `optional/l4d2_allow_cs_weapons.smx`, `optional/l4d2_weapon_spawn_variety.smx`, `optional/l4d2_blind_infected.smx`, `optional/l4d2_nobhaps.smx`, `optional/l4d2_nospitterduringtank.smx`, `optional/l4d2_saferoom_detect.smx`, `optional/l4d2_saferoom_item_remove.smx`, `optional/l4d2_setscores.smx`, `optional/l4d2_si_ffblock.smx`, `optional/l4d2_unsilent_jockey.smx`, `optional/l4d2_weaponrules.smx`, `optional/l4d_bash_kills.smx`, `optional/l4d_equalise_alarm_cars.smx`, `optional/l4d_jockey_ledgehang.smx`, `optional/l4d_pounceprotect.smx`, `optional/l4d_tank_damage_announce.smx`, `optional/l4d_thirdpersonshoulderblock.smx`, `optional/l4d_weapon_limits.smx`, `optional/lerpmonitor.smx`, `optional/nosaferoomkits.smx`, `optional/fix_pill_pass.smx`, `optional/ratemonitor.smx`, `optional/rock_stumble_block.smx`, `optional/si_fire_immunity.smx`, `optional/smart_ai_rock.smx`, `optional/starting_items.smx`, `optional/teamflip.smx`, `optional/temphealthfix.smx`, `optional/eq_finale_tanks.smx`, `optional/l4d2_drop_secondary.smx`, `optional/l4d2_m2_control_eq.smx`, `optional/l4d2_nosecondchances.smx`, `optional/l4d2_si_staggers.smx`, `optional/l4d2_slowdown_control.smx`, `optional/l4d2_spitblock.smx`, `optional/l4d2_uniform_spit.smx`, `optional/l4d_tank_painfade.smx`, `optional/l4d_texture_manager_block.smx`, `optional/l4d_tankpunchstuckfix.smx`, `optional/despawn_health.smx`, `optional/checkpoint-rage-control.smx`, `optional/l4d2_profitless_ai_tank.smx`, `optional/l4d2_hunter_no_deadstops.smx`, `optional/l4d2_tank_attack_control.smx`, `optional/l4d2_tank_announce.smx`, `optional/boomer_horde_equalizer_refactored.smx`, `optional/l4d2_bw_rock_hit.smx`, `optional/l4d2_tank_damage_cvars.smx`, `optional/l4d2_getup_slide_fix.smx`, `optional/l4d2_hybrid_scoremod_zone.smx`, `optional/l4d2_uncommon_blocker.smx`, `optional/fix_engine.smx`, `optional/l4d2_collision_adjustments.smx`, `optional/l4d2_stats.smx`, `optional/l4d2_melee_shenanigans.smx`, `optional/specrates.smx`, `optional/l4d2_dominatorscontrol.smx`, `optional/l4d2_fix_spawn_order.smx`, `optional/l4dhots.smx`, `optional/l4d_tank_rush.smx`, `optional/l4d2_ladder_rambos.smx`, `optional/noteam_nudging.smx`, `optional/l4d2_tank_horde_monitor.smx`, `optional/charger_incap_damage.smx`, `optional/staggersolver.smx`, `optional/l4d2_nobackjumps.smx`, `optional/l4d_common_ragdolls_be_gone.smx`, `optional/l4d2_tankrage.smx`, `optional/l4d2_ledgeblock.smx`, `optional/l4d2_weapon_attributes.smx`, `optional/l4d2_static_shotgun_spread.smx`, `optional/l4d2_godframes_control_merge.smx`, `optional/l4d2_getup_fixes.smx`, `optional/l4d2_hittable_control.smx`, `optional/readyup.smx`, `optional/si_class_announce.smx`, `optional/l4d_tank_control_eq.smx`, `optional/cfg_motd.smx`, `optional/l4d_boss_percent.smx`, `optional/l4d_boss_vote.smx`, `optional/caster_system.smx`, `optional/caster_assister.smx`, `optional/pause.smx`, `optional/panel_text.smx`, `optional/spechud.smx`, `optional/slots_vote.smx`, `optional/witch_and_tankifier.smx`, `optional/l4d2_magnum_incap.smx`, `confoglcompmod.smx`, `match_vote.smx`.

#### `confogl_plugins.cfg`

6 plugin names: `optional/survivor_mvp.smx`, `optional/l4d2_antibaiter.smx`, `optional/l4d2_playstats.smx`, `optional/l4d2_skill_detect.smx`, `optional/autopause.smx`, `optional/l4d2_tongue_timer.smx`.

#### `confogl_off.cfg`

No matching load/addcvar declarations; teardown commands still matter.



## 8. Optional LinuxGSM operational wrapper

[LinuxGSM pinned source](https://github.com/GameServerManagers/LinuxGSM/tree/98be8a9808465f9ad7b8329344704e8808d834c3), [config pin](https://github.com/GameServerManagers/Game-Server-Configs/tree/0908d34ab7cb933ea569bf68f2d2ee03a9e31b49). Linux-only optional wrapper, not selected; no official publisher container image established. 97 distinct explicit assignments in pinned l4d2server/_default.cfg: 
- `ip`, `port`, `clientport`, `defaultmap`, `maxplayers`, `startparameters`, `extraparams`, `workshopmods`, `stats`, `displayip`, `postalert`, `statusalert`
- `discordalert`, `discordwebhook`, `emailalert`, `email`, `emailfrom`, `gotifyalert`, `gotifytoken`, `gotifywebhook`, `iftttalert`, `ifttttoken`, `iftttevent`, `ntfyalert`
- `ntfytopic`, `ntfyserver`, `ntfytoken`, `ntfyusername`, `ntfypassword`, `ntfypriority`, `ntfytags`, `matrixalert`, `matrixhomeserver`, `matrixtoken`, `matrixroom`, `pushbulletalert`
- `pushbullettoken`, `channeltag`, `pushoveralert`, `pushovertoken`, `pushoveruserkey`, `rocketchatalert`, `rocketchatwebhook`, `slackalert`, `slackwebhook`, `telegramapi`, `telegramalert`, `telegramtoken`
- `telegramchatid`, `telegramthreadid`, `telegramsilentnotification`, `curlcustomstring`, `stoponlyifnoplayers`, `stoponlyifnoplayersallcommands`, `warnplayerstimer`, `updateonstart`, `maxbackups`, `maxbackupdays`, `stoponbackup`, `fastdlexclude`
- `consolelogging`, `logdays`, `querydelay`, `ansi`, `sleeptime`, `appid`, `steamcmdforcewindows`, `branch`, `betapassword`, `steammaster`, `stopmode`, `querymode`
- `querytype`, `consoleverbose`, `consoleinteract`, `gamename`, `engine`, `glibc`, `systemdir`, `executabledir`, `executable`, `servercfgdir`, `servercfg`, `servercfgdefault`
- `servercfgfullpath`, `backupdir`, `gamelogdir`, `lgsmlogdir`, `consolelogdir`, `lgsmlog`, `consolelog`, `alertlog`, `postdetailslog`, `lgsmlogdate`, `consolelogdate`, `logtimestamp`
- `logtimestampformat`
Nine active sample server.cfg names listed in section 2. Profile defaults: stats off, updateonstart off, stopmode3 quit (30-second timeout lead), querymode2 GameDig/gsquery valve protocol, maximum four backups/30-day retention, stoponbackup on; warnplayerstimer0, stoponlyifnoplayers off. These are wrapper defaults, not PSMS decisions. Monitoring locks, bounded query, status-alert provider, credentials, failure handling and update permission are separate. Notification tokens/webhooks and public display IP are protected. Actual workshop_core.sh path expands collections, downloads via SteamCMD item/API; legacy _legacy.bin is symlinked into serverfiles/left4dead2/addons/item.vpk rather than Valve's documented addons/workshop path. Workshop list state in datadir/selfname-workshop.txt; confirm link targets, exact client/addon behavior, missing items/security and running stop/restart effects; never auto-update or remove files without authorization. Backup can stop a server by wrapper default; restore only proven with a test.

## 9. Remaining verification / documentary completion boundary

- Acquire only authorized server/client independently of Git, capture actual stable package/branch/manifests, Linux/Windows host dependencies and startup help.
- Enumerate runtime `cvarlist`/help/command responses for native server context, confirm exact default/range/units/apply phase, filter client-only/internal/developer/cheat controls. No asserted 4,193 supported operator controls. Verify current native config grammar and all actual map/mode/mission manifests, mode-specific restrictions, lobby/player admission paths and known password issue.
- Test process/query/RCON/readiness and Steam master/direct matchmaking on owned host; inspect TCP/UDP bind, passwords/allowlists, game versions and group admission. Confirm protected value redaction and console auth boundaries.
- Exercise hibernation, map transitions, occupied drain, stop/restart, timeout/kill/crash, loss of live session, logs, ban persistence and separate durable backup restoration; do not promise full campaign resume.
- Optional profiles: isolated actual stable MM/SM version/ABI, plugin availability, permission enforcement, DB migrations, gamedata update and restart, Workshop install/update/remove and client match, competitive profile load/unload and capacity extensions. None adopted.
- Confirm legal/licensing, user entitlement, authorized distribution and third-party license review before packaging. Selection of game/runtime/platform policy remains deferred until comparative design gate.

**Evidence notes:** publisher pages establish distribution/feature behavior, SteamDB is a dated external metadata mirror, extracted convar/map lists are community evidence, exact linked repository pins establish optional implementation source evidence, wrapper defaults are not game defaults. The developer wiki was not consistently retrievable; do not treat URL alone as verified contents. No independently acquired binary or runtime test. Candidate requirements remain traceable and additive.
