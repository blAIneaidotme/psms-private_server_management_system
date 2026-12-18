# Soldier of Fortune II: Double Helix — independent capability inventory

**Date:** 2026-12-18  
**Status:** Documentary discovery complete. Requirements candidates only; no approved architecture, implementation, deployment or compatibility certification.  
**Scope:** One game family with Silver/Gold, historical intermediate, MP Test/Demo, legacy dedicated and alternate engine/mod subprofiles. These are subprofiles within the existing selected edition entry, not new game-family/edition targets. User-operated private-server management remains the product purpose; do not promote individual titles.

## Independent findings

This game family differs fundamentally from persistent MMORPG worlds. Native match/map sessions have a transient lifecycle; configs, maps/mod manifests, logs, bans and optional administrative data persist independently. Classic native executables use legacy 32-bit game/host dependencies and version-specific protocols. Community replacements and patches are separate profiles requiring independent provenance, validation and licensing. The documented SoF2Plus MP-MV branch can expose Silver and Gold endpoints for one logical match while its Demo build is separate; modern modules and legacy QVM/native ABI support differ. Native dedicated versus LAN mode and alternative master directories are distinct from reachability and admission.

Optional 1fx mod profiles are not stock features. The original and adapted mod use SQLite for administrative data, including live in-memory copies that must be flushed; modern 1fxplus includes its own migrations, game/log/optional country databases and optional socket logging. SoF2Plus recording/playback adds a replay artifact but not a demonstrated save/resume mechanism. Session restart, process restart, schema migration, configuration changes and replay are therefore independent operations.

The [versioned configuration catalogue](SOLDIER-OF-FORTUNE-II-CONFIGURATION-CATALOGUE.md) preserves native documentation, pinned community source evidence and compatibility limits. It does not claim full knowledge of the closed legacy executable.

## Candidate groups

Each row is a requirements-discovery candidate, including conditional and unverified capabilities. Do not require every server to implement every row. Preserve the original identifiers in cross-game comparison.

### Distribution, platform and version identity

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| SOF2-001 | Authorized acquisition | Track lawful retail/offline Gold or original install, historical dedicated-server artifacts and independently acquired data; no bundled client/game assets. |
| SOF2-002 | Distribution profiles | Distinguish original Silver, intermediate native patches, Gold, MP Test/Demo, community-patched executable and replacement engine. |
| SOF2-003 | Protocol identity | Record exact engine banner, network protocol, game-module version and client revision; don't infer one from the filename or package label. |
| SOF2-004 | Patch history | Preserve source/version, package origin, file hashes and supported migration paths for historical patches and independently maintained builds. |
| SOF2-005 | Binary provenance | Distinguish publisher originals from reworked binaries and source builds; do not execute unreviewed unsigned community artifacts. |
| SOF2-006 | Build recipe | Record pinned source, toolchain, CMake flags, debug/release, architecture, build results, dependency versions and license. |
| SOF2-007 | Windows host | Validate native Windows dedicated process and correct working directory, console/service supervision, file ACLs and required libraries. |
| SOF2-008 | Linux host | Validate native legacy i386/dedicated binary and loader/library compatibility, executable permissions, case-sensitive paths and process supervision. |
| SOF2-009 | Modern engine architecture | Verify replacement-engine x86/x64/ARM64 artifacts individually; build availability does not prove client/mod compatibility. |
| SOF2-010 | Legacy ABI | Distinguish legacy QVM and DLL/SO builds, engine architecture, pointer/handle translation limitations and original runtime patches. |
| SOF2-011 | Modern ABI | Verify modern native game module build/version and engine ABI; never load a module solely because architecture matches. |
| SOF2-012 | Game module inventory | Keep stock, original 1fx, adapted 1fxmod, 1fxplus, SDK-derived and other community profiles independent. |
| SOF2-013 | License boundaries | Record engine, game module, game assets and third-party mod/data permissions separately before distribution. |
| SOF2-014 | Offline provisioning | Preserve authorized package/installer, hashes, dependencies, config templates and optional mod backups outside Git. |
| SOF2-015 | Platform/host distinction | Support Linux and Windows PSMS clients/management; independently validate actual server OS/architecture and client compatibility. |

### Networking, discovery and admission

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| SOF2-016 | Deployment topology | Identify dedicated process, optional game module and supporting services per logical deployment. |
| SOF2-017 | Dedicated versus hosted | Distinguish dedicated internet, LAN, and listen/client-hosted modes; validate dedicated startup setting for selected executable. |
| SOF2-018 | Endpoint allocation | Track per-instance UDP game/query endpoints, IP bind, protocol, optional IPv6, actual sockets and collisions. |
| SOF2-019 | Multiprotocol topology | Represent a single shared match with different Silver and Gold listening endpoints where proven; separate from two independent instances. |
| SOF2-020 | Demo build | Treat Demo as its own build and protocol; no multiprotocol Silver/Gold/Demo assumption. |
| SOF2-021 | Advertised identity | Separate server hostname, actual bind, externally reachable address and browser-advertised metadata. |
| SOF2-022 | LAN and direct connection | Verify local discovery and direct address join independently of internet master list availability. |
| SOF2-023 | Master registration | Distinguish publisher legacy, community master heartbeat, alternative/secondary master values and intentional non-listing. |
| SOF2-024 | External client discovery | Determine whether a client can browse an alternative directory without changes; direct connection may differ from master browsing. |
| SOF2-025 | Directory independence | Record DNS, external service outages and registration success separately from server readiness or client admission. |
| SOF2-026 | Slot allocation | Distinguish total, playing, spectator, reserved/private slots and bots; validate effective limits. |
| SOF2-027 | Admission password | Distinguish match/server entry password, private-slot credential and administrative RCON credential; verify no-secret state. |
| SOF2-028 | Access rules | Discover IP/subnet bans, allow/deny exceptions, per-IP connection limits and player-name restrictions; validate address handling. |
| SOF2-029 | Connectivity checks | Measure authorized UDP query responses, private and public joinability, NAT/firewall config, and external reachability without unwanted exposure. |
| SOF2-030 | Network throttling | Discover rate, ping limits, flood protection, timeouts and per-client resource limits; measure actual bandwidth and conditions. |
| SOF2-031 | Concurrency and isolation | Allow independent instances with distinct endpoints, home paths, secrets, logs and data; owner currently plans one active game deployment. |
| SOF2-032 | External trust | Track external status trackers, DNS/master servers, optional identity/network services and information disclosed; no required third-party registration without approval. |

### Start, supervision and match lifecycle

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| SOF2-033 | Launch identity | Record exact executable, arguments, dedicated setting, fs_game, config file, starting map and working directory. |
| SOF2-034 | Boot prerequisite checks | Validate dependency availability, authorized base data, case and paths, ABI/module loading and configuration before process start. |
| SOF2-035 | Startup phases | Separate process creation, config execution, mod initialization, map load, socket activation, client-ready state and directory advertisement. |
| SOF2-036 | Readiness | Test expected protocol-specific status and permitted client join/map load; don't use process or heartbeat alone. |
| SOF2-037 | Stop lifecycle | Identify console-mediated quit/killserver and service stop behavior, DB flush/recording closure and failure boundaries. |
| SOF2-038 | Map change | Distinguish full map load, map restart, gametype restart, native mapcycle and server process restart. |
| SOF2-039 | Maintenance drain | Provide match-end or scheduled maintenance choices, notifications and player handling; classify data-loss/wait implications. |
| SOF2-040 | Crash and restart | Identify unexpected exit, core/debug log, restart loops, stale state and readiness after recovery; avoid assuming match resumes. |
| SOF2-041 | Scheduled operation | Consider start/stop and map/match scheduling, config rotation and safe coexistence with optional wrapper. |
| SOF2-042 | Resource enforcement | Measure legacy or replacement process CPU, memory, disk, ping and download load; confirm host suitability with actual configuration. |
| SOF2-043 | Live logs and process console | Capture stdout/stderr and native console access with platform-specific methods; retain context and redact secrets. |
| SOF2-044 | Update validation | Test pinned binary/mod/data compatibility and staged rollback; preserve prior executable, ABI, configs and mutable state. |

### Config, rules, maps and content controls

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| SOF2-045 | Configuration layers | Separate native engine startup variables, cfg scripts, module tables, runtime console changes, archived state and optional wrapper settings. |
| SOF2-046 | Configuration discovery | Index exact cvar declarations/flags and sample settings per version and game module; preserve common/unique identifiers. |
| SOF2-047 | Config path resolution | Track basepath, homepath and fs_game precedence, working directory, per-user hidden directories, symlinks and generated config. |
| SOF2-048 | Config mutation semantics | Distinguish set/seta/sets, script execution, startup-only, latched, archive, ROM and serverinfo scope; verify effective readback. |
| SOF2-049 | Config safety | Treat executable cfg and vstr/exec chaining as command execution, not inert key/value files; inspect dependencies and protect secrets. |
| SOF2-050 | Rules and gametypes | Discover DM/TDM/INF/ELIM/CTF/DEM and optional module-specific modes; verify map support and client compatibility. |
| SOF2-051 | Match limit settings | Discover time, score, frag, round limits, warm-up and overtime or match-extension rules. |
| SOF2-052 | Team management | Discover team size/balance, team switch, lock, spectator and match roster options; preserve mode-specific semantics. |
| SOF2-053 | Gameplay rule controls | Inventory native and mod-specific gameplay rules, respawn, friendly fire and other settings without selecting balance defaults. |
| SOF2-054 | Bot configuration | Discover bot support, counts, skill, adding/removing and map navigation compatibility; separate bot population from players. |
| SOF2-055 | Vote policy | Discover vote enablement, eligibility, allowed vote choices, delays, duration, cancellation and override; validate permissions. |
| SOF2-056 | Competition policy | Discover match/competition mode, structured rounds, scoring, roster/ready/team lock and referees where profile supports them. |
| SOF2-057 | Map inventory | Track map identifiers and authorized packages, gametype compatibility, required data and engine-specific metadata. |
| SOF2-058 | Rotation mechanism | Support native sv_mapcycle file and script-driven nextmap/vstr alternatives only where validated; verify initial map and transition. |
| SOF2-059 | Mixed rotations | Discover gametype per map and validation/fallback against missing maps or incompatible modes. |
| SOF2-060 | Random-generation settings | Investigate RMG seed/terrain/time/size controls and generated-map determinism/profile support; no claim of identical world on restart. |
| SOF2-061 | Custom maps and packages | Manifest authorized PK3 archives, source, hash, version, compatible profiles and load order; don't reproduce existing map assets. |
| SOF2-062 | Client/host asset parity | Verify required base/additional packs and client-side mod dependencies for each version, including filename case and precedence. |
| SOF2-063 | Pure mode | Assess native pure package consistency, module restrictions, and replacement-engine multiprotocol incompatibilities; not universally enforceable. |
| SOF2-064 | Download control | Identify native and mod download enablement, client opt-in, rates, allowed files and transfer behavior; restrict distribution to authorized content. |
| SOF2-065 | Smart download | Discover replacement-engine map-focused package list and per-protocol additional packs; note conflict with pure checks. |
| SOF2-066 | Client mod signaling | Identify Gold/Silver client-mod identifiers and advertised gametype versus actual mode; preserve transparent metadata for operators. |
| SOF2-067 | Mod lifecycle | Support profile-specific mod installation, selection, upgrade, dependency checks, disable/rollback and coexistence; validate native libraries and QVM trust. |
| SOF2-068 | Config resets | Distinguish explicit profile configuration reset from map restart or durable database reset; preview affected files and preserved custom values. |

### Administration, operational authority and security

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| SOF2-069 | Local console control | Discover engine and game console command registration, argument syntax and privilege/context by build. |
| SOF2-070 | Remote administration | Discover native RCON and optional mod remote mechanisms; test available scope and response behavior, not assumed universal API. |
| SOF2-071 | RCON security | Treat legacy UDP remote administrative credentials as sensitive and potentially unencrypted; avoid public administrative exposure, secret logging and unrestricted command forwarding. |
| SOF2-072 | Scoped permissions | Distinguish full engine/RCON control from in-game player, moderator, admin levels, referee and individual command authority. |
| SOF2-073 | Role provisioning | Discover admin identity by IP/subnet/password or modern profile-specific identity; verify add/remove, revocation and least privilege. |
| SOF2-074 | Command registry | Catalog literal administrator long/short names, variable thresholds and engine handler names; validate compiled variant and runtime permission. |
| SOF2-075 | Player identity and slots | Distinguish display name, dynamic slot, IP/alias, supported GUID and account/admin identity; avoid ambiguous targeting. |
| SOF2-076 | Moderation | Discover kick, ban, mute, ban duration, subnet/exception and unban/list actions; verify persistence and privacy. |
| SOF2-077 | Player communication | Discover server announcements, messaging, MOTD, chat moderation and voting notifications with scoped authorization. |
| SOF2-078 | Match controls | Discover map selection, restart, time/score extensions, team/competition operations, bot and vote controls; mark disruptive actions. |
| SOF2-079 | Operational inspection | Discover server status, serverinfo/systeminfo, entity and user inspection within profile; apply redaction and access control. |
| SOF2-080 | Legacy anti-cheat | Identify native PunkBuster dependency, build availability, configuration, service behavior and current support uncertainty; do not assume disabled means secure. |
| SOF2-081 | Patch/security posture | Identify known legacy engine risks and publisher/community mitigation status; verify exact binaries and security provenance rather than testing live targets. |
| SOF2-082 | Network minimization | Constrain access to required endpoints/interfaces, supervised process identity, and optional service egress; evaluate legacy isolation requirements. |
| SOF2-083 | Untrusted modules and scripts | Treat libraries, QVMs, PK3 package inputs, configs and map scripts as untrusted; review origins and execution privileges. |
| SOF2-084 | Operator audit | Record approved actor, selected deployment, command/outcome, moderation reasons and config changes without retaining secret credentials. |
| SOF2-085 | Privacy policy | Protect IPs, GUIDs, aliases, admin passwords, logs, records and demo user info; don't publicly expose them by default. |
| SOF2-086 | Command error handling | Capture accepted/rejected results, timeouts, partial application and postcondition checks; avoid retrying destructive operations blindly. |

### Persistence and recovery

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| SOF2-087 | State model | Distinguish transient map/match/session state from config, admin lists, optional SQLite, scores/logs and recordings. |
| SOF2-088 | Stock durable data | Trace config files, ban/admin lists, logs, maps and profiles; do not assume stock full-world saves or persistent match snapshots. |
| SOF2-089 | Session records | Discover optional mod session carryover and match/map transition semantics; validate what survives process restart. |
| SOF2-090 | Legacy SQLite layout | Capture independently stored users, bans, aliases, scores and associated mod files; validate effective paths and schema. |
| SOF2-091 | Legacy volatile DB | Discover in-memory copies and disk flush/map exit or shutdown timing; backup disk-only may lag live admin changes. |
| SOF2-092 | Modern SQLite layout | Capture game.db, logs.db, optional country.db, schema migration levels and associated records separately. |
| SOF2-093 | Modern volatile DB | Track gameDb in memory plus backup/sync behavior and independent logging database; verify quiesce and restore. |
| SOF2-094 | Ban lifetimes | Distinguish persistent, temporary and end-of-map bans, expiration and migration semantics; validate retained state. |
| SOF2-095 | DB migration | Validate schema/version migrations on copies, preserve source DBs, module version and migration evidence; no automatic conversion across mods. |
| SOF2-096 | Recordings | Discover replacement-engine server-side demo record/start/stop/play, format/version and location; distinguish spectator replay from playable save restore. |
| SOF2-097 | Replay isolation | Validate replay-induced map/module/gametype change, occupied slots, restoration of prior configuration and compatible recording version. |
| SOF2-098 | Recording privacy | Discover anonymization/pseudonymization, access, retention and storage growth; record consent and minimize identity data. |
| SOF2-099 | Backup inventory | Capture config, authorized manifests, mod assets, persistent data, log/recording policy and runtime/build references; exclude credentials from Git. |
| SOF2-100 | Backup consistency | Identify mutable in-memory/SQLite state, concurrent writers and active demos; require verified flush/checkpoint or quiesced export. |
| SOF2-101 | Restore validation | Restore into isolated compatible profile; test moderation/admin state, config/rotation, packages, client connection and recording where applicable. |
| SOF2-102 | Rollback and reset | Distinguish redeploy known build, fresh match, reset mod administration database, config reset and complete instance deletion; require explicit scope. |
| SOF2-103 | Retention | Consider independent retention policies for log files, SQLite records, crashes, backups and recordings; monitor disk growth and privacy. |
| SOF2-104 | Failure recovery | Handle missing map, incompatible module, corrupted database, incomplete config and startup failure with tested rollback rather than endless restart. |

### Observability and optional services

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| SOF2-105 | Query protocol | Discover Quake3-family UDP status/info queries per protocol/engine, distinct from RCON and external server list. |
| SOF2-106 | Status normalization | Capture actual map, game mode, max/player/bot slots, version, ping, server flags and availability per endpoint; record freshness and unsupported fields. |
| SOF2-107 | Multiprotocol status | Associate different protocol endpoints with one logical match if confirmed; avoid double-counting population or treating siblings independently. |
| SOF2-108 | Operational telemetry | Observe rate, network load, CPU/memory, disk, map transitions and log events; distinguish native/derived metrics. |
| SOF2-109 | Optional stats | Identify mod scores, match results and possible external trackers; preserve independence, data privacy and missing-data semantics. |
| SOF2-110 | Socket logging | Discover optional 1fxplus socket logging destinations, identity, schema, availability and redaction; not a universal admin API. |
| SOF2-111 | External country/VPN checks | Record optional IP/country lookup or IPHub dependency and credentials, privacy, egress and outage behavior; no automatic requirement. |
| SOF2-112 | Crash evidence | Identify debug versus release stack traces, symbols and crash dump locations; protect diagnostics and test disk retention. |
| SOF2-113 | Wrapper profile | Record LinuxGSM optional launcher, config precedence, query mode, stop policy, package acquisition and service assumptions separately. |
| SOF2-114 | Cross-platform supervision | Discover Linux systemd/tmux and Windows console/service options; no specific supervisor selected. |
| SOF2-115 | Evidence and compatibility gate | Verify installed package, native flags, query/authority, host/client, maps/mods, persistence and recovery per selected profile before describing support. |

**Total: 115 grouped capability candidates.**

## Remaining validation

No game files were acquired, executable started, network target probed, client connected, live RCON command sent, data mutated or deployment created. Installed original/Gold/Demo build, protocol and actual working legacy/runtime dependencies, approved alternative engine and mod builds, native cvars/flags/command authority, map/module compatibility, external discovery, storage/flush/recovery and resource requirements must be verified before any integration. Community claims and sample settings are not certified native behavior.

This completes the selected independent documentary passes, not comparative analysis or design approval. Preserve the complete cross-game union of candidate requirements and exceptional behavior. The owner's initial functioning integration cohort remains AzerothCore and LandSandBoat after owner review of proposed design. No new architecture, adapter contract, runtime, UI or host policy is selected. No gameplay content, existing assets, proprietary executable or private data is included.
