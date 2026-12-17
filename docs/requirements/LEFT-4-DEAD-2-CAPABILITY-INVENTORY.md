# Left 4 Dead 2 — independent capability inventory

**2026-12-17 | Documentary discovery complete; validation pending.** Publisher dedicated server, session/campaign-based Source multiplayer shooter. Candidate requirements only; no architecture, adapter, integration, deployment, host or optional extension selection. Selected game family: Left 4 Dead 2, not the original Left 4 Dead. See [configuration and operational evidence catalogue](LEFT-4-DEAD-2-CONFIGURATION-CATALOGUE.md), [native name index 01](LEFT-4-DEAD-2-NATIVE-INDEX-01.tsv), [02](LEFT-4-DEAD-2-NATIVE-INDEX-02.tsv), [03](LEFT-4-DEAD-2-NATIVE-INDEX-03.tsv).

## Discovery conclusions

- Separate Steam dedicated app 222860 (public build 26770943) and client app 550 (public build 26770911), dated November 24, 2026 in SteamDB. Estimated native Linux installation 9.12 GiB (4.39 GiB compressed); Windows 9.04 GiB (4.38 GiB compressed), separate shared/OS depots. No downloaded assets, binaries, credentials or game data in repositories. No publisher current server hardware minimum established.
- Linux and Windows native x86 32-bit server runtimes; check dependencies and OS/ABI independently. Game/query UDP, RCON TCP, Steam matchmaking/discovery and lobby reservation are distinct endpoints/conditions. Current password admission unverified; a historical Valve issue reports problems with sv_password. Search key, LAN, group, discovery and private admission are not interchangeable. Never assert private access without actual negative tests.
- Hibernation is running/idle, lobby reserved is not necessarily playable, map/mission/round/live campaign progression is not a persistent saved world. No proven native save/resume of an entire live campaign. Safe maintenance boundary may be chapter, round, final campaign or approved immediate interruption, not world-save cadence.
- Native mixed-module command/ConVar names fully indexed from an extracted community list: 4,193 unique names (3,326 ConVars; 867 commands). Exact current stable-server runtime, flag semantics, values/ranges and command availability remain unverified; 14 campaigns and 57 chapter identifiers are observed map reference, 42 mode ID leads span current/older and unverified forms.
- Optional Metamod/SourceMod stable source, Left4DHooks, L4DToolZ and Competitive Rework considered independently. Native, optional and wrapper controls cannot be merged blindly. SourceMod 132 literal declarations across inspected 58 sources (75 commands/57 ConVars); 17 core cfg and 17 active sourcemod.cfg keys, 21 admin permission mappings. Left4DHooks 574 literal API declaration leads. Nine competitive match profiles, 269 confogl setting names/113 load names across selected ZoneMod config fragments. LinuxGSM 97 wrapper assignments/9 sample cfg keys; Workshop update path and stop/default distinctions recorded. All separate evidence counts, not capability-group additions.

## Candidate capability groups

Classifications are provisional, for later simultaneous comparison. Similar features elsewhere are not considered equivalent until semantics, scope and constraints are compared. Each numbered row is one independently traceable candidate group from this discovery pass.

### Shared candidates (20)

| ID | Capability candidate | Evidence / constraints |
|---|---|---|
| L4D2-001 | Distribution identity | Independent publisher server app 222860, client app 550, branch/build/depot metadata; record verified package identity and client compatibility. |
| L4D2-002 | Authorized acquisition | Separate user-owned client, server/Workshop packages and Git; acquisition entitlement, anonymous SteamCMD where valid, no redistribution. |
| L4D2-003 | Install staging | Estimate installed/transfer size, temporary space and interrupted-download recovery; independent validation and integrity checks. |
| L4D2-004 | OS/profile selection | Native Linux and Windows 32-bit host profiles; PSMS client OS separate; no assumption of containers. |
| L4D2-005 | Dependencies/ABI | Check 32-bit libraries, executable/loader and per-OS dependency/ABI; record exact dependencies before start. |
| L4D2-006 | Resource model | Separate idle/hibernating, active player, map loading and addon peak resource demand; benchmark CPU/RAM/storage/network. |
| L4D2-007 | Deployment isolation | Per-instance installation/config/log/data/mod paths and least-privilege service user; avoid shared mutable dependencies. |
| L4D2-008 | Configuration provenance | Track native defaults, operator edits, upstream and wrapper templates, per-instance deltas and effective state. |
| L4D2-009 | Endpoint allocation | Allocate bind interface, UDP gameplay/query, TCP management, clientport, NAT and firewall without collisions. |
| L4D2-010 | Credentials and entitlement | Redact RCON, server/access, optional Steam tokens, DB and notification secrets; no repo copies. |
| L4D2-011 | Lifecycle state | Distinguish installing, starting, online, in-game, idle/hibernating, draining, stopping, failed and maintenance. |
| L4D2-012 | Readiness | Process, network query, discovery, admin handshake, game/map and client connection readiness independently. |
| L4D2-013 | Monitoring | Bounded timeouts, retries, failure classification, log redaction, measurements and health history. |
| L4D2-014 | Operator authority | Restrict configuration, administrative commands, mod execution, updates, recovery and process management separately. |
| L4D2-015 | Maintenance scheduling | Warn/drain rather than assume a safe immediate stop; explicit authorization for install/validate/update/restart. |
| L4D2-016 | Backup scope | Coherent backups of durable config, logs, mod metadata and optional databases; no live-state resume guarantee. |
| L4D2-017 | Recovery validation | Test restore separately, pin compatible version and verify effective permissions/configs; rollback availability unknown. |
| L4D2-018 | Audit and evidence | Record source, profile, version, actual command outcome, effective configuration, actor and timestamp without secrets. |
| L4D2-019 | Concurrency | Independent ports, processes, package versions and state; user one active deployment does not limit other operators. |
| L4D2-020 | Compatibility uncertainty | Mark observed, reported, unknown, unsupported or runtime-verified per release; never infer native support from wrapper. |

### Conditional/reusable candidates (30)

| ID | Capability candidate | Evidence / constraints |
|---|---|---|
| L4D2-021 | SteamCMD workflow | Anonymous app acquisition where supported; resume/retry, app_update/validate and branch availability separated. |
| L4D2-022 | Steam master discovery | Publication/advertised address, region/tags and master heartbeat optional without guaranteeing admission. |
| L4D2-023 | Steam identity | External Steam player IDs and possible game-server token; no verified mandatory token for this title. |
| L4D2-024 | Source query protocol | A2S_INFO/PLAYER/RULES leads, challenges and fragmented packets; verify actual game endpoint. |
| L4D2-025 | Source TCP RCON | Password-protected plaintext protocol; separate authentication, safe network access, typed commands, response correlation. |
| L4D2-026 | Native command reflection | Runtime command/cvar discovery and flag evaluation; don't expose mixed client/development-only names. |
| L4D2-027 | Console log plane | Console IO, log on/off, destination, rotation/flush, command echo, error evidence; private player metadata. |
| L4D2-028 | Advanced server settings | Types, bounds/unit, source flags and effect scope; distinguish startup-only, immediate, next map and restart. |
| L4D2-029 | Layered cfg execution | CFG command semantics, autoexec, exec, server.cfg and map events, unknown settings and safe quoting. |
| L4D2-030 | Role and identity stores | SteamID, IP/name and optional group/role mappings; reject ambiguous targets, explicit root authority. |
| L4D2-031 | Native ban persistence | banid/addip, list/remove, separate user/IP files, read before write, avoid silently clearing lists. |
| L4D2-032 | Vote channel | Native game voting not identical to admin permission; eligibility/quorum/timeout/rules are mode-dependent. |
| L4D2-033 | Content policy | Consistency, pure-policy commands, allowed downloads/uploads/whitelists, VAC restrictions. |
| L4D2-034 | Workshop content | Publisher Steam Workshop items/collections, authorized acquisition, updates, provenance, dependencies and client matching. |
| L4D2-035 | Addon manifest | VPK identity, location, load order, mode policy, conflicts, checksums and rollback availability. |
| L4D2-036 | Executable content governance | Scripts and native plugins/extensions run code; review signatures/provenance, capability and compatibility. |
| L4D2-037 | Optional native plugin loader | Metamod loader selected only per OS/ABI; validate loader chain and fail closed on unsupported versions. |
| L4D2-038 | Optional plugin framework | SourceMod plugin lifecycle, extensions, config and data, version dependencies and error surfaces. |
| L4D2-039 | Plugin permissions | SourceMod admin flags/groups/immunity/overrides; root, password and cheat permissions separated from operator authority. |
| L4D2-040 | Plugin command registration | Declared console/admin/server commands and ConVars as evidence; dynamic/conditional commands require runtime verification. |
| L4D2-041 | Plugin storage | Optional SQLite/MySQL profiles, admin cache/clientprefs, plugin-specific schemas and migrations separate from native server. |
| L4D2-042 | Gamedata maintenance | Optional SourceMod automatic update config separate from process restart; staged approval, update/rollback testing. |
| L4D2-043 | Plugin config changes | Generated configuration, map-time reapply, load/unload/reload and warmode locks. |
| L4D2-044 | Optional host supervisor | LinuxGSM wrapper version, start/stop/query/monitor locking and status; don't require it. |
| L4D2-045 | Wrapper backup/update policy | Stop-on-backup and update-on-start can mutate live state; separate review and change authorization. |
| L4D2-046 | Notifications | Optional wrapper alert providers, tokens/webhooks, status/offline and resource alerts; redact identities. |
| L4D2-047 | Optional content automation | LinuxGSM collection expansion, workshop list and legacy symlinks, SteamCMD downloads; reconcile actual state. |
| L4D2-048 | External service degradation | Steam master/auth/Workshop/CDN and update sites can fail separately; offline/LAN claims require tests. |
| L4D2-049 | Session-oriented shutdown | Warn, drain, map/campaign boundary, quit and bounded escalation; no invented saveworld. |
| L4D2-050 | Player/session identity privacy | Steam IDs, IPs, chats, log and optional statistics; purpose limitation and retention. |

### Game/profile-specific candidates (69)

| ID | Capability candidate | Evidence / constraints |
|---|---|---|
| L4D2-051 | Dedicated versus listen | Independent Source dedicated instance versus client-hosted listen or Valve-hosted server; no remote official-server management. |
| L4D2-052 | L4D2 app packaging | App 222860, shared/OS depots 222861/2/3, distinct app 550 client build; current metadata pinned with date. |
| L4D2-053 | L4D2 native launch | srcds_run/srcds_linux/srcds.exe, -game left4dead2, -strictportbind, -ip, -port and plus-console syntax. |
| L4D2-054 | Launch and cfg precedence | +map, +servercfgfile, +clientport, -maxplayers and cfg reexec; runtime apply and override test. |
| L4D2-055 | Master publication policy | -nomaster, sv_lan, region, tags and group visibility are discovery controls, not guarantees of privacy. |
| L4D2-056 | Lobby-only policy | sv_allow_lobby_connect_only controls connection path; test direct, lobby, invite and reconnect separately. |
| L4D2-057 | Group association | sv_steamgroup ID and exclusive policy, first-player and membership semantics historically conflicting. |
| L4D2-058 | Search-key policy | sv_search_key matchmaking filter is distinct from admission password and group. |
| L4D2-059 | Historical password gap | sv_password historical Valve issue reports inconsistent admission; verified positive/negative tests before private label. |
| L4D2-060 | Client lobby selector | Client-side mm_dedicated_force_servers, official-only matching flag; cannot control via server as assumed. |
| L4D2-061 | Lobby reservation lifecycle | Reservation ID/state, grace/timeout, stale lobby and empty/full sessions; no conflation with server availability. |
| L4D2-062 | Quick Match scope | Official versus any/community selection from publisher update; may affect discoverability independently. |
| L4D2-063 | Steam GSLT uncertainty | sv_setsteamaccount not in dump; conflicting guides/incorrect app ID; require actual supported procedure before token. |
| L4D2-064 | L4D2 query and RCON | Common UDP/TCP 27015 with separate semantics and clientport 27005; strict bind and actual endpoints verified. |
| L4D2-065 | Hibernation enablement | sv_hibernate_when_empty and postgame delay; idle server stays running. |
| L4D2-066 | Hibernation scheduling | Hibernation tick/latency and resource behavior, wake by admission, prevent false failure alarms. |
| L4D2-067 | Live campaign state | Campaign/chapter and safe-room state, survivors' items/health, no full persistent world save assumed. |
| L4D2-068 | Round/team score state | Versus and Scavenge round sequence/score, team position and restart loss; mode-dependent. |
| L4D2-069 | Campaign manifest | 14 campaigns/57 chapter IDs observed community reference; actual shipped map resources/mission graph validate. |
| L4D2-070 | Map identity | Distinct built-in, imported L4D1, custom, dev/test and mode-specific arenas; no asset redistribution. |
| L4D2-071 | Map vs mission sequence | mapcycle list versus mission chapter progression; optional SM nextmap/voting distinct. |
| L4D2-072 | Map launch/change controls | map, changelevel, changelevel2 semantics differ; verify session transition and client effects. |
| L4D2-073 | Mode eligibility | sv_gametypes advertised list versus actual mode; eligibility and lobby compatibility separately. |
| L4D2-074 | Mode selection | mp_gamemode dev-only replicated lead; validate effective mode from map/lobby/console and scripts. |
| L4D2-075 | Core cooperative mode | Coop mode ordinarily four humans; progression, AI allies and mode-specific settings. |
| L4D2-076 | Realism mode | Realism independent rule profile, same map applicability not assumed. |
| L4D2-077 | Versus mode | Standard eight humans, two teams/rounds, competitive policy and live-match interruption sensitivity. |
| L4D2-078 | Survival mode | Arena/time-based session; differs from endless persistent world and campaign. |
| L4D2-079 | Scavenge mode | Round/objective arena model, teams/score, distinct map suitability. |
| L4D2-080 | Mutation profiles | 19 numbered mutation, six community mutation, five newer/ported ID leads; exact availability/missions verify. |
| L4D2-081 | Legacy/prototype modes | Two historical team and five prototype mode IDs; retain as unverified rather than expose. |
| L4D2-082 | Difficulty | z_difficulty values Easy/Normal/Hard/Impossible leads, mode/vote/config restrictions. |
| L4D2-083 | Engine slot cap | maxplayers command and -maxplayers launch flag, plugin support differs; verify hard bounds. |
| L4D2-084 | Visible capacity | sv_visiblemaxplayers query advertisement distinct from actual available player slots. |
| L4D2-085 | Mode capacity | Human/bot/team/reservation/visible/engine slots are separate and mode-dependent. |
| L4D2-086 | AI director | Director difficulty/spawn/state, restricted cheat flags and script overrides; not unrestricted admin surface. |
| L4D2-087 | Survivor bot policy | director_no_survivor_bots cheat-flagged, bot substitution and human occupancy are distinct. |
| L4D2-088 | Gameplay rules | Director, survivor, infected, weapons, items, physics and scoring settings captured as raw names; authority/limits unknown. |
| L4D2-089 | Development/cheat boundary | Developer, cheat, hidden and protected flags across modules; exclude internal controls by default. |
| L4D2-090 | Mixed module index | All 4,193 command/ConVar names and scope/flags/parameter hints indexed; not 4,193 supported server settings. |
| L4D2-091 | Native net rate | sv_minrate/maxrate and cmd/update rates; reported bounds not current guarantee, network performance testing. |
| L4D2-092 | Tick-rate uncertainty | Do not advertise unsupported native tickrate or assume modded tick extensions; validate ABI and performance. |
| L4D2-093 | Voice policy | sv_voiceenable, sv_alltalk, codec, mode/team access; privacy and client expectations. |
| L4D2-094 | MOTD/host display | MOTD, hostfile and mapcycle separate assets/settings; external URLs and content under operator authority. |
| L4D2-095 | Disconnect/timeout controls | sv_timeout, reservation timeout and grace are distinct; avoid treating disconnect as process failure. |
| L4D2-096 | Native moderation commands | Kick/kickid, banid, removeid, addip/removeip, writeid/writeip, identity and persistence checks. |
| L4D2-097 | Native votes | Map/difficulty/restart/kick/return-to-lobby voting leads, mode restrictions and authority separation. |
| L4D2-098 | Native graceful stop | quit via console; sv_shutdown native name but exact scheduling unknown; warning/drain and exit check. |
| L4D2-099 | Crash/session loss | Do not promise campaign resume after crash or update; optional stats external from native gameplay session. |
| L4D2-100 | Workshop location precedent | Valve addons/workshop versus non-workshop addons; wrapper legacy VPK symlinks differ. |
| L4D2-101 | Mode-specific addon restrictions | addonconfig.cfg and official competitive restriction boundary; authorized private policy only. |
| L4D2-102 | VScript extended mutations | Squirrel/DirectorOptions and custom rules, script version and effective precedence; executable behavior. |
| L4D2-103 | Server/client addon matching | Custom campaigns and VPK assets need compatible client files; no guaranteed auto-download. |
| L4D2-104 | L4D2 SourceMod stable profile | 1.12.0.7267 and 1.12 Metamod source pins; stable versus dev, game-specific ABI. |
| L4D2-105 | SM stable plugin catalog | 75 registered command names and 57 ConVars, exact source paths versus actual loaded plugin surface. |
| L4D2-106 | SM reserved slots | sm_reserve_type, sm_reserved_slots, sm_hide_slots; mode/engine/lobby interactions. |
| L4D2-107 | SM target selectors | @all, #userid and SteamID differences; review multi-target moderation separately. |
| L4D2-108 | SM match warmode | sm_warmode_on/off unload/lock/refresh many plugins; state transition with permissions and reversibility. |
| L4D2-109 | Left4DHooks ABI | 574 native/forward declaration leads; SDKTools/SDKHooks/DHooks, OS and gamedata compatibility. |
| L4D2-110 | L4DToolZ capacity | Optional sv_maxplayers and sv_force_unreserved, fork-specific semantics, no native assumption. |
| L4D2-111 | L4DToolZ lobby unreserve | Unreserve is not equivalent to increase slots, verify permission/admission. |
| L4D2-112 | Competitive profiles | Nine pinned Competitive Rework modes, distinct profile versions, matching game rules. |
| L4D2-113 | Competitive config layering | shared_cvars/settings, confogl, actual match values, 269 literal setting-name leads; effective state and rollback. |
| L4D2-114 | Competitive plugin orchestration | 113 literal plugin-load names, shared/protected plugins, reverse-order teardown and plugin lock state. |
| L4D2-115 | Competitive slot changes | mv_maxplayers compatibility behavior/restoration on unload; no equivalence to native maxplayers. |
| L4D2-116 | Competitive host dependencies | README SourceMod 1.12+, Linux glibc >=2.35, Windows; version testing before use. |
| L4D2-117 | LinuxGSM L4D2 settings | 97 pinned wrapper assignments and nine sample native cfg keys; exact profile and semantics. |
| L4D2-118 | LinuxGSM workshop path | Collection expansion, legacy _legacy.bin symlink, workshop list and cleanup differ from publisher guidance. |
| L4D2-119 | L4D2 validation matrix | Native OS, actual build, mode/map, admission/lobby, hibernation/query/stop, mod/SM optional paths separately tested. |

**Total: 119 candidate groups** (20 shared / 30 conditional / 69 game/profile-specific; classifications not approved abstractions).

## Acceptance / evidence gaps

Discovery is complete at documentary level, not runtime certification. Before implementing or claiming support, test actual authorized Windows/Linux stable packages, dependencies, startup args, effective defaults and server-side reflection, native commands and permission boundaries, Steam discovery and lobby/negative admission paths, map/mutation/client combinations, hibernation/readiness, network/RCON restrictions, warn/drain/quit/crash and durable backup restoration. Verify optional extension build compatibility, config precedence, actual plugin/command names and admin flags, DB migrations, Workshop clients and source locations, competitive profile load/unload and rollback. No native campaign restore, required GSLT, current password failure, arbitrary native tick-rate, official Docker image, all map/mode variants or full native supported operator-control set established. Record the exact results later, not guessed support. Preserve selected design gate and initial AzerothCore/FFXI functional implementation cohort.

## Evidence sources

- [Valve L4D2 app announcements](https://store.steampowered.com/news/app/550), [SteamDB server depots](https://steamdb.info/app/222860/depots/), [Steam network port guidance](https://help.steampowered.com/en/faqs/view/2ea8-4d75-da21-31eb), [Steamworks generic game-server API](https://partner.steamgames.com/doc/api/ISteamGameServer).
- [Valve historical password/admission issue](https://github.com/ValveSoftware/Source-1-Games/issues/3416), [Extended Mutation System](https://www.l4d.com/blog/post.php?id=9915), [Workshop dedicated server locations](https://store.steampowered.com/oldnews/9982?l=english), [mode-specific addon policy](https://store.steampowered.com/news/posts/?appids=550&enddate=1370565381&feed=steam_community_announcements).
- [Community extracted cvar/command evidence](https://convars.l4d2node.org/), [community map catalogue](https://admin.jackz.me/docs/maps). Build not independently matched; runtime exposure and metadata require validation.
- [Metamod stable pin](https://github.com/alliedmodders/metamod-source/tree/a78d0292e9682f2821ae6fea95760f83260f0e9b), [SourceMod stable pin](https://github.com/alliedmodders/sourcemod/tree/a691828de46308ed6abfb55f8726a5a16ec3c842), [SourceMod stable downloads](https://www.sourcemod.net/downloads.php?branch=stable), [Left4DHooks pin](https://github.com/SilvDev/Left4DHooks/tree/7672bdefc4e03a693ae7fdc06e470df41b4cc069), [L4DToolZ pin](https://github.com/accelerator74/l4dtoolz/tree/662ff91cfb2fd64c49d82b9123124a6cabeadba1), [Competitive Rework pin](https://github.com/SirPlease/L4D2-Competitive-Rework/tree/85139a242fafc913add3862c7066880b0ed9b991), [LinuxGSM pin](https://github.com/GameServerManagers/LinuxGSM/tree/98be8a9808465f9ad7b8329344704e8808d834c3), [config pin](https://github.com/GameServerManagers/Game-Server-Configs/tree/0908d34ab7cb933ea569bf68f2d2ee03a9e31b49). Optional source snapshots are evidence, not endorsements or installed compatibility.
