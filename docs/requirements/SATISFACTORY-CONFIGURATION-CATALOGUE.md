# Satisfactory — configuration and operational catalogue

**Date:** 2026-12-18  
**Companion:** [109 grouped candidates](SATISFACTORY-CAPABILITY-INVENTORY.md)  
**Status:** Versioned documentary index; no exact-current binary or live schema acquired. No source code, user save, credentials, or game assets copied. Identifiers below are leads, not runnable settings or a merged schema.

## Evidence counts and scope

| Evidence layer | Count |
|---|---:|
| HTTPS function names matched in pinned client and OAS functions | 24 |
| OAS save-header field leads | 12 (11 documented native + 1 secondary extra) |
| UDP state enum values / named substate IDs | 4 / 8 |
| Native CLI argument tokens | 10 |
| Documented native/legacy INI field paths | 15 |
| Global option identifiers, old and new | 10 |
| Known console name leads / additional secondary console names | 8 / 7 |
| Creative Mode UI labels / earlier OAS example rule identifiers | 15 / 11 |
| Optional wrapper Dockerfile environment names plus bootstrap-only inputs | 27 |
| Optional wrapper INI override mappings | 11 |
| Optional FRM indexed read / write endpoint rows | 76 / 5 |
| Optional FRM current config key suffix rows | 24 |

Reproduction: directly read the repositories at pins listed in S4/S10/S11. Extract `function: 'Name'` literals from APIClient.js and cross-check the 24 OAS function directories. For OAS request and response records read the properties tree (including manually noted referenced components); do not mistake documentation for actual server payloads. Save header fields from the OAS schema properties. Wrapper names from Dockerfile ENV blocks plus two optional first-claim secret input references in run.sh; INI translation extracted from explicit run.sh array lines. FRM rows from xref endpoint table entries in `json/_read.adoc` and `json/_write.adoc`, config suffixes/types from `config/current/config.adoc` table. Other named fields from the cited documentary sources. Counts are separate, potentially overlapping and not new capability groups.

## Release and acquisition evidence (S1–S3)

| Profile | Evidence |
|---|---|
| Current publisher release | 1.2.5.3, 2026-12-15; patch mirror CL 588266; publisher hotfix announcement. |
| Steam dedicated tool | App 1690800; x64 native Windows depot 1690801 and Linux depot 1690802. Public + experimental both build 27395949 as observed 2026-12-18. Separate client app 526870; verify actual network changelist. |
| Reported depot sizes | Windows 14.46 GiB disk / 3.38 GiB download; Linux 2.61 GiB disk / 1.41 GiB download (SteamDB metadata, excludes runtime additions/caches/saves and may change). |
| Launch metadata | Windows FactoryServer.exe with -log -unattended; Linux FactoryServer.sh. |
| 1.0 | Replaced legacy multiport layout, introduced modern HTTPS/query and TLS-based management. |
| 1.1 | Adds reliable messaging TCP listener and configurable allocation. |
| 1.2 | Creative Mode terminology; further networking changes, test save/profile compatibility. |
| 1.2.5.0+ | Console/PC peer-hosted crossplay, not console joining dedicated servers; no cross-progression per official FAQ. |

PC authorized Steam/Epic game clients can play on the PC dedicated server regardless of the acquisition channel per wiki; console hosting/joining unsupported by dedicated server even though hosted-session crossplay exists. No PS3 title support implied. Do not assume older branch packages are available or cross-version saves load. Use native distro or separately validate third-party wrapper, VM/container runtime and architecture. No image chosen.

### Listener matrix

| Endpoint | 1.1+ documented behavior |
|---|---|
| Primary 7777 TCP | Gameplay-associated traffic and HTTPS API. |
| Primary 7777 UDP | Gameplay and lightweight status/query. |
| Reliable messaging 8888 TCP | Additional game transport. Explicit bind collision fails; auto-range default start 8888 length 512 with configured external range when remapped. |
| Legacy 15000 / 15777 | Historical pre-1.0 ports, not current required endpoints. |
| Mod endpoint(s) | Only for validated optional mod, e.g. FRM separate web port; not native. |

Primary port can increment if busy; report actual binding and port-keyed identity. Reliable port explicitly chosen or dynamically allocated; advertised reliable port is part of client handshake. Standard port translation unsupported by wiki; use correct externally advertised primary mapping. Do not indiscriminately open ranges; identify intended actual listener. Verify IPv4/v6 and firewall and both game transports separately. See S3 publisher 1.1 port changes.

## HTTPS API (S4)

Endpoint /api/v1, POST JSON function/data envelope for normally structured calls (some data-less queries may allow GET; verify). UTF-8 and optional supported compression; Authorization bearer generally required. TLS always, with generated self-signed cert or user-provisioned cert chain/private key under FactoryGame/Certificates. Validate/pin identity on explicit trust; reject unexpected cert changes, don't copy third-party insecure curl examples. Game-player join ticket header X-FactoryGame-PlayerId is client/backend/version-specific; no need to acquire genuine player identities for ordinary management. Distinct native player authentication and application credentials; broad app tokens are long-lived and require explicit rotation/revocation and an independent operational authorization layer. The community-documented privilege labels are NotAuthenticated, Client, Administrator, InitialAdmin, APIToken. Insecure local access option is evidence of a risky capability, not recommended behavior.

The 24 functions below were matched in pinned client and OAS. Field paths show exact lower-camel examples from older third-party schema, not guaranteed wire field casing. Wiki documentation uses upper-camel request parameters, lower-camel responses according to community corrections. Preserve contradictions instead of normalizing without live tests. Fields may be absent in one source: `GetAdvancedGameSettings` wiki documents CreativeModeEnabled / AdvancedGameSettings, while OAS refers to appliedAdvancedGameSettings. `RunCommand` wiki also reports ReturnValue absent from older OAS response. Native responses may contain an empty body, structured error, accepted ongoing work or binary data; 200, 201, 202, 204 cases require interpretation by operation/current build. Confirm application-level success and actual state. Upload uses multipart data JSON envelope plus saveGameFile attachment and optional charset field; download returns a file or error, not a normal data map.

| Function | Request field leads | Response field leads | Operational meaning |
|---|---|---|---|
| `HealthCheck` | `data.clientCustomData` | `data.health`, `data.serverCustomData` | Read tick-health/custom data; no auth. |
| `VerifyAuthenticationToken` | — | — | Validate issued token. |
| `PasswordlessLogin` | `data.minimumPrivilegeLevel` | `data.authenticationToken` | Game/initial bootstrap, not routine app login. |
| `PasswordLogin` | `data.minimumPrivilegeLevel`, `data.password` | `data.authenticationToken` | Player/admin authentication; not routine app login. |
| `QueryServerState` | — | `data.serverGameState`, `data.serverGameState.activeSessionName`, `data.serverGameState.numConnectedPlayers`, `data.serverGameState.playerLimit`, `data.serverGameState.techTier`, `data.serverGameState.activeSchematic`, `data.serverGameState.gamePhase`, `data.serverGameState.isGameRunning`, `data.serverGameState.totalGameDuration`, `data.serverGameState.isGamePaused`, `data.serverGameState.averageTickRate`, `data.serverGameState.autoLoadSessionName` | Read session, readiness, metrics and progression. |
| `GetServerOptions` | — | `data.serverOptions`, `data.pendingServerOptions` | Read applied and pending options. |
| `GetAdvancedGameSettings` | — | `data.appliedAdvancedGameSettings` (OAS reference; wiki differs) | Read creative/advanced settings. |
| `ApplyAdvancedGameSettings` | `data.appliedAdvancedGameSettings` (referenced schema) | — | Mutates rules; can irreversibly activate Creative Mode. |
| `ClaimServer` | `data.serverName`, `data.adminPassword` | `data.authenticationToken` | First claim, replaces InitialAdmin credential. |
| `RenameServer` | `data.serverName` | — | Change name after claim. |
| `SetClientPassword` | `data.password` | — | Change admission password; invalidates earlier client tokens. |
| `SetAdminPassword` | `data.password` | `data.authenticationToken` | Change admin secret; invalidates earlier client/admin tokens; returns replacement. |
| `SetAutoLoadSessionName` | `data.sessionName` | — | Set next-start autoload target without immediately loading. |
| `RunCommand` | `data.command` | `data.commandResult`; wiki additionally reports ReturnValue | Privileged arbitrary command; audit intent and command result. |
| `Shutdown` | — | — | Request shutdown; verify prior save and observe exit. |
| `ApplyServerOptions` | `data.updatedServerOptions` | — | Apply string-map changes; pending may need restart. |
| `CreateNewGame` | `data.newGameData`, `data.newGameData.sessionName`, `data.newGameData.mapName`, `data.newGameData.startingLocation`, `data.newGameData.bSkipOnboarding`, `data.newGameData.advancedGameSettings`, `data.newGameData.customOptionsOnlyForModding` | — | Create and load new session; loading interrupts HTTPS. |
| `SaveGame` | `data.saveName` | — | Persist named save of live session. |
| `DeleteSaveFile` | `data.saveName` | — | Destructive deletion of a single file. |
| `DeleteSaveSession` | `data.sessionName` | — | Destructive deletion of every save in named session. |
| `EnumerateSessions` | — | `data.sessions`, `data.currentSessionIndex`; nested sessionSaveStruct/saveHeader | Enumerate sessions/header arrays and current index. |
| `LoadGame` | `data.saveName`, `data.enableAdvancedGameSettings` | — | Load file; possible 202/pending; explicit Creative Mode guard. |
| `UploadSaveGame` | `data.data.saveName`, `data.data.loadSaveGame`, `data.data.enableAdvancedGameSettings`, `saveGameFile` | — | Multipart import; optionally immediately load. |
| `DownloadSaveGame` | `data.saveName` | binary attachment or JSON error | Binary save download or structured error. |

### Save metadata and file identity leads

OAS save header properties (native eleven fields plus saveLocationInfo, explicitly noted by OAS as not documented officially):

- `saveVersion`
- `buildVersion`
- `saveName`
- `saveLocationInfo`
- `mapName`
- `mapOptions`
- `sessionName`
- `playDurationSeconds`
- `saveDateTime`
- `isModdedSave`
- `isEditedSave`
- `isCreativeModeEnabled`

Sessions group SaveHeaders by session name; verify exact file identity and selected current-session index. Distinguish active session name, autoload session name, and named save; creating/loading/upload-load can change active world and cause expected HTTPS interruption. Save version and build are separate IDs. Binary download/import integrity, sanitization, name conflicts, flags and membership require verification. Native named saves and rotating autosaves are not equivalent to a complete backup.

## Lightweight UDP query (S5)

Documentary packet leads from reproduced protocol. Little-endian, envelope protocol version 1, request/response type identifiers 0/1, request cookie for correlation, terminator. Response field leads: Cookie, ServerState, ServerNetCL, ServerFlags, NumSubStates, SubStates, ServerNameLength, ServerName. Each substate has ID and version counter; validate lengths/endianness/response identity and unknown additions. Do not rely blindly on indexed byte-offset typos; compare exact shipped protocol. A missing UDP response is not confirmation of offline state and shouldn't lead to unconditional restart. Query is available during save/map loads, HTTPS temporarily not; startup may expose neither.

| State enum | Meaning |
|---|---|
| 0 Offline | Client-side concept; running server does not send it as response. |
| 1 Idle | Running, no active save loaded. |
| 2 Loading | Map/save transition; HTTPS unavailable. |
| 3 Playing | Loaded, intended joinable; confirm actual game reachability. |

Modded flag bit 0, reserved/custom flags 1–4 documented. Substate IDs: 0 ServerGameState -> QueryServerState; 1 ServerOptions -> GetServerOptions; 2 AdvancedGameSettings -> GetAdvancedGameSettings; 3 SaveCollection -> EnumerateSessions; 4–7 Custom1–Custom4. Cache invalidation is not a reliable change event log; re-fetch on change and after reset, tolerate unknown IDs and counter wrap. Prefer bounded lightweight polling to repeated heavy HTTPS calls. Query response changelist must correspond to client.

## Global native settings, CLI, console (S1, S3, S7)

### Server options (10 identifiers across pinned historical OAS and later secondary observations)

Native effective and pending maps contain string values, not a complete typed schema. Observed secondary sample reports nine keys (including WeatherPreset, AgreeToCrashUpload and EnableSeasonalEvents); seven older OAS example keys include the opposite historic seasonal key, giving ten distinct identifier leads. Confirm exact current generated values and application scope. Other identity fields are accessed through distinct functions, not these option keys.

| Key lead | Concern | Qualification |
|---|---|---|
| `FG.DSAutoPause` | empty-world pause | Bool-like string; later observe pause, not process stop |
| `FG.DSAutoSaveOnDisconnect` | disconnect save | Bool-like string; verify per-player vs last player |
| `FG.AutosaveInterval` | autosave cadence | Seconds in API/console reported, minutes UI; validate 0/off and default |
| `FG.ServerRestartTimeSlot` | daily restart time | Seconds vs minutes not interchangeable; secondary UI time UTC, reported minutes and 1440 default/sentinel; verify |
| `FG.NetworkQuality` | network preset | Secondary levels 0–3 Low/Medium/High/Ultra; pending restart observed |
| `FG.SendGameplayData` | gameplay telemetry | Consent-controlled; historical defaults differ |
| `FG.DisableSeasonalEvents` | seasonal control old spelling | Pinned older OAS example and wiki legacy INI; validate inversion |
| `FG.EnableSeasonalEvents` | seasonal control newer spelling | Secondary actual response; pending until restart reported |
| `FG.WeatherPreset` | weather selection | Secondary actual response; validate number-to-preset mapping |
| `FG.AgreeToCrashUpload` | crash data consent | Secondary actual response; separate from gameplay telemetry |

UI/identity setting leads: Server Name, Admin Password, Player Password Protection, Auto-Load Session Name, Auto Pause, Auto-Save on Player Disconnect, Send Crash Reports, Server Restart Interval/Schedule, Autosave Interval, Send Gameplay Data, Network Quality, Seasonal Events, Weather Preset. Current labels and defaults not verified directly. Secondary reported weather presets: Default, Dry, Wet, The Great MASSAGE-2(AB)b, Clear, Raining Kittens & Puppies, Extreme; validate actual IDs/enum and scope before use. UI reports daily UTC clock rather than arbitrary restart duration; 1440.0 may indicate special value; no reset schedule selected. Wiki and secondary guides disagree on default autosave time (UI example 10 minutes versus config default 300 seconds); native rotate count 3 versus wrapper default 5. One secondary run observed Stop/quit without a new save; never assume graceful exit creates a final save. Explicitly save/confirm first and verify restart maintenance. Apply pending options only after effective observation.

### CLI option leads (10)

| Option | Operational purpose |
|---|---|
| `-Port` | Primary game/query/HTTPS port; may increment |
| `-ReliablePort` | Explicit reliable messaging port |
| `-ExternalReliablePort` | Explicit advertised reliable port |
| `-multihome` | Bind requested address; verify effective route |
| `-DisablePacketRouting` | Packet router option |
| `-DisableSeasonalEvents` | Seasonal content |
| `-ini` | CLI file/section/key override |
| `-Log` | Log output |
| `-NewConsole` | Windows console variant |
| `-Unattended` | Unattended operation |

### INI field path leads (15, including legacy)
Path: install-relative FactoryGame/Saved/Config/LinuxServer or WindowsServer. Verify actual file generation on first graceful exit. Stop before edits; engine may rewrite on exit. Overlay flags/CLI can override files, and provider/wrapper can regenerate them each start. Numeric values, scaling and defaults must be tested for installed build.

| File | Section | Key | Concern |
|---|---|---|---|
| `Engine.ini` | `URL` | `Port` | Primary TCP/UDP |
| `Engine.ini` | `/Script/ReliableMessaging.ReliableMessagingTCPFactory` | `PortRangeBegin` | Reliable range beginning |
| `Engine.ini` | `/Script/ReliableMessaging.ReliableMessagingTCPFactory` | `PortRangeLength` | Reliable range length |
| `Engine.ini` | `/Script/ReliableMessaging.ReliableMessagingTCPFactory` | `ExternalPortRangeBegin` | Externally advertised range start |
| `Engine.ini` | `CrashReportClient` | `bImplicitSend` | Crash submission |
| `Engine.ini` | `/Script/OnlineSubsystemUtils.IpNetDriver` | `InitialConnectTimeout` | Initial timeout |
| `Engine.ini` | `/Script/OnlineSubsystemUtils.IpNetDriver` | `ConnectionTimeout` | Existing connection timeout |
| `Engine.ini` | `/Script/FactoryGame.FGSaveSession` | `mNumRotatingAutosaves` | Retention count |
| `Game.ini` | `/Script/Engine.GameSession` | `MaxPlayers` | Player capacity |
| `Engine.ini` | `/Script/OnlineSubsystemUtils.IpNetDriver` | `NetServerMaxTickRate` | Networking tick limit |
| `Engine.ini` | `/Script/OnlineSubsystemUtils.IpNetDriver` | `LanServerMaxTickRate` | LAN tick limit |
| `Engine.ini` | `/Script/SocketSubsystemEpic.EpicNetDriver` | `NetServerMaxTickRate` | Epic networking tick limit |
| `Engine.ini` | `/Script/SocketSubsystemEpic.EpicNetDriver` | `LanServerMaxTickRate` | Epic LAN tick limit |
| `Engine.ini` | `/Script/Engine.Engine` | `NetClientTicksPerSecond` | Client networking tick value |
| `GameUserSettings.ini` | `/Script/FactoryGame.FGGameUserSettings` | `FG.DisableSeasonalEvents` | Historical documentation line; syntax/semantics disputed |

In addition, secondary reporting of mIntValues/mFloatValues in GameUserSettings.ini indicates an encoded option collection, not a flat property map. Verify flags and exact parsing. Do not hand-edit ServerSettings.PORT.sav as INI. Changing tick ceiling from documented 30 cannot compensate for CPU/memory saturation; late-game benchmarking required. The four-player default is tuning guidance, not validation of arbitrary large player numbers. GC/UObject and world streaming leads appear in wrapper/extension evidence; do not assume safe changes.

### Known command/console-variable names (8)

- `quit`
- `stop`
- `exit`
- `server.SaveGame`
- `server.GenerateAPIToken`
- `server.InvalidateAPITokens`
- `FG.DedicatedServer.AllowInsecureLocalAccess`
- `FG.AutosaveInterval`

Other secondary console leads (7; older or possible host-specific commands, not confirmed in chosen build):

- `FG.DSAutoPause`
- `FG.DSAutoSaveOnDisconnect`
- `FG.ServerRestartTimeSlot`
- `FG.WeatherPreset`
- `FG.EnableSeasonalEvents`
- `FG.NetworkQuality`
- `TriggerWorldSave`

`RunCommand` is generic admin execution; supported names, syntax, permissions and return values must be verified; no general unqualified console shell. No verified native full player roster/kick/ban command set or RCON interface established from this pass. No insecure-local-access or public API token values. Explicit native application revocation may affect every third-party app; show consequence and retest.

## Creative Mode (formerly Advanced Game Settings, S8)

1.2 renamed UI, historical API functions/fields retain older terminology. Save-level enablement cannot be undone for the same save through supported gameplay; achievements disabled. Applying advanced settings can trigger enablement automatically. Admin/host enables, subsequently players can use permitted creative controls; player and server scopes differ. Treat new world selection and loading with enable flag as explicit irreversible decisions; retain unaffected backup.

Documented UI labels and scope (15):

| Label | Documented scope |
|---|---|
| No Build Cost | Player |
| Flight Mode | Player |
| No Power | World |
| No Unlock Cost | World |
| Unlock Alternative Recipes Instantly | World |
| Keep Inventory | Player |
| Give Items | Player/action |
| God Mode | Player |
| No Fuel | World |
| Disable Arachnid Creatures | World |
| Set Starting Tier | World / creation only |
| Set Game Phase | World/action |
| Unlock All Tiers | World/action |
| Unlock All Research in the MAM | World/action |
| Unlock All in the AWESOME Shop | World/action |

Earlier pinned OAS example keys (11):

- `FG.GameRules.NoPower`
- `FG.GameRules.StartingTier`
- `FG.GameRules.DisableArachnidCreatures`
- `FG.GameRules.NoUnlockCost`
- `FG.GameRules.SetGamePhase`
- `FG.GameRules.UnlockAllResearchSchematics`
- `FG.GameRules.UnlockInstantAltRecipes`
- `FG.GameRules.UnlockAllResourceSinkSchematics`
- `FG.PlayerRules.NoBuildCost`
- `FG.PlayerRules.GodMode`
- `FG.PlayerRules.FlightMode`

Do not guess mapping for newer No Fuel, Keep Inventory, Give Items or unlock actions not represented in this earlier example. Validate actual GetAdvancedGameSettings response and mutability, whether per-player options appear through server API, value sets and creation-only restrictions. Some functionality is a state-mutating action, not a persistent reversible flag; Keep Inventory choices reported as equipment-only, everything or nothing. Use separate explicit authorization for mass-unlock, item spawning or save-state change.

## Storage evidence (S1, S6, S7)

| Root/profile | Documented location or path relative to root |
|---|---|
| Linux runtime user SaveGames root | ~/.config/Epic/FactoryGame/Saved/SaveGames |
| Windows interactive root | %LocalAppData%/FactoryGame/Saved/SaveGames |
| Windows NSSM system account example | %WINDIR%/System32/config/systemprofile/AppData/Local/FactoryGame/Saved/SaveGames |
| Windows NetworkService example | %WINDIR%/ServiceProfiles/NetworkService/AppData/Local/FactoryGame/Saved/SaveGames |
| Within SaveGames | server/ (session .sav files) |
| Within SaveGames | blueprints/ (separate and may be absent before first creation) |
| Within SaveGames | ServerSettings.PORT.sav (port-keyed binary settings, not plaintext INI) |
| Install relative | FactoryGame/Saved/Config/LinuxServer or WindowsServer; logs under FactoryGame/Saved/Logs |
| Install relative optional TLS | FactoryGame/Certificates/cert_chain.pem and private_key.pem |

Binary settings file documented keys: ServerName, AutoLoadSessionName, AdminPassword, ClientPassword, ServerSecret, CertificateData. Treat as sensitive and avoid direct modification; changing primary port may select a different settings file. Resetting file is a destructive identity change, not a simple password rotation. Store separately with authorization, not shared in public backups. Save headers indicate build, duration and ownership/scopes, world simulation and per-player progression in the selected save. Verify blueprint, mod, external data, and settings separately. Local save import/export possible, but importing save alone does not necessarily recreate identity, passwords, runtime settings or additional files.

## Optional mod profiles (S9)

SML 3.7.0 introduced dedicated build capability, SMM 3+ and ficsit-cli support local or remote install file management over filesystem or (S)FTP; prefer secure transport/least privilege, stop before changing mods and prevent automatic restart/update while staging. Detect FactoryServer executable and actual OS; pin mod-loader/game/mod versions and side-specific distributions (WindowsServer/LinuxServer; player mods as needed). Verify dependency constraints, enabled profile, permission, mod references and checksums; don't assume all mods host-compatible or clients can join unmodded. Mod content and licenses separate from management package. Capture versioned config and save dependencies; removing a mod can alter or break persistence. Validate optional ports and APIs. No mods installed.

## Optional Docker wrapper evidence (S10)

Former wolveix namespace moved to robtme. Pin d6bd11d2975e343f0943d7654401e5afad72a321. The extraction below is source observation, not endorsed image selection, and may differ from tagged releases.

Environment declaration or bootstrap context (27 names):

- `AUTOSAVENUM`
- `BACKUPLIMIT`
- `DEBUG`
- `DISABLESEASONALEVENTS`
- `GAMECONFIGDIR`
- `GAMESAVESDIR`
- `LOG`
- `MAXOBJECTS`
- `MAXPLAYERS`
- `MAXTICKRATE`
- `MULTIHOME`
- `PGID`
- `PUID`
- `SERVERGAMEPORT`
- `SERVERMESSAGINGPORT`
- `SERVERNAME`
- `SERVERSTREAMING`
- `SKIPUPDATE`
- `STEAMAPPID`
- `STEAMBETA`
- `STEAMBETAID`
- `STEAMBETAKEY` — sensitive input
- `TIMEOUT`
- `VMOVERRIDE`
- `VERSION`
- `SERVERADMINPASSWORD` — sensitive input
- `SERVERPASSWORD` — sensitive input

INI CLI mappings (11 explicit translations):

| INI | Section | Key | Wrapper input |
|---|---|---|---|
| `Engine` | `/Script/FactoryGame.FGSaveSession` | `mNumRotatingAutosaves` | `AUTOSAVENUM` |
| `Engine` | `/Script/Engine.GarbageCollectionSettings` | `gc.MaxObjectsInEditor` | `MAXOBJECTS` |
| `Engine` | `/Script/OnlineSubsystemUtils.IpNetDriver` | `LanServerMaxTickRate` | `MAXTICKRATE` |
| `Engine` | `/Script/OnlineSubsystemUtils.IpNetDriver` | `NetServerMaxTickRate` | `MAXTICKRATE` |
| `Engine` | `/Script/OnlineSubsystemUtils.IpNetDriver` | `ConnectionTimeout` | `TIMEOUT` |
| `Engine` | `/Script/OnlineSubsystemUtils.IpNetDriver` | `InitialConnectTimeout` | `TIMEOUT` |
| `Engine` | `ConsoleVariables` | `wp.Runtime.EnableServerStreaming` | `SERVERSTREAMING` |
| `Game` | `/Script/Engine.GameSession` | `ConnectionTimeout` | `TIMEOUT` |
| `Game` | `/Script/Engine.GameSession` | `InitialConnectTimeout` | `TIMEOUT` |
| `Game` | `/Script/Engine.GameSession` | `MaxPlayers` | `MAXPLAYERS` |
| `GameUserSettings` | `/Script/Engine.GameSession` | `MaxPlayers` | `MAXPLAYERS` |

Behavior to preserve for comparison:
- /config mount contains gamefiles, logs, saved (server & blueprint roots) and backups. Source creates a symlink to saved root; assess permissions, mount persistence and guard against path mistaken for disposable.
- Default update on start with SteamCMD validation; skip-update can be ignored for fresh install; selects public/experimental or beta ID/key. Source checks partial install manifest and may fall back to installed version on update error; verify actual post-update version. Do not store beta key or secret in logs.
- Backup script copies only saved/server on startup after update check, retains count, skips unchanged saves to avoid crash loops rotating out good backups. This does not cover blueprint/settings/mod/INI or guarantee pre-update copy. Explicit external transaction/verification required.
- Wrapper declares its own autosave count, player cap, tick rate, timeout, GC/object limit and streaming settings, not native defaults. Timeouts are mapped into multiple configuration layers; verify each effective value.
- Initialization adjusts UID/GID and writable roots and may prune logs; debug mode exits with environment and selectively redacts known secrets. Treat all environment dumps as sensitive. Bootstrap may claim with provided admin/name/client password and ignores later values when already claimed. Source calls HTTPS locally with skipped certificate verification; do not copy trust behavior into PSMS.
- Wrapper health checks only native HTTPS HealthCheck healthy result and can be unavailable during loads. Signal forwarding/wait attempts graceful exit, but not evidence of last save completion. Use separate save/ready/maintenance observations.

## Optional Ficsit Remote Monitoring (S11)

Pinned FRM docs commit 70aba33d3b0ceef727b54c12678a295b4221b9ad. Adds web/WS (default 8080, own auth), native game-port API extension function frm (POST/endpoint, ALL calls on game thread), plus webhook and optional serial channels. Native TLS does not imply FRM write authorization, and separate native application versus FRM token should not be conflated. Some reads have no auth and reveal sensitive world/player data. Restrict endpoints, verify TLS or isolation and rate/size limits; large getAll/getFactory may cause simulation hiccups. Mod GameThread column from separate FRM web documentation, not the native game-port transport. No mod support claim.

As of 1.2 FRM docs report configuration migrated from old .cfg files to FGUserSettings stored in GameUserSettings.ini. Dedicated prefix FicsitRemoteMonitoring.Server vs host/single-player FicsitRemoteMonitoring. Legacy SerialDevices.cfg, DiscIT.cfg, MonitoringConfig.cfg, WebServer.cfg retained for reference but not read by current profile; no auto migration. Older auth page still refers to WebServer.cfg; validate against new config authentication key and actual headers rather than silently following legacy instructions. Token-bearing endpoints use documented X-FRM-Authorization header lead. Settings invalid for configured profile may be dropped at save.

### Indexed read endpoints (76; docs table, not live registered route inventory)

| Resource | Endpoint | Game Thread per mod table |
|---|---|---|
| Chat | `getChatMessages` | Yes |
| Factory | `getAssembler` | No |
| Factory | `getBlender` | No |
| Factory | `getConstructor` | No |
| Factory | `getConverter` | No |
| Factory | `getElevators` | No |
| Factory | `getEncoder` | No |
| Factory | `getFactory` | No |
| Factory | `getSmelter` | No |
| Factory | `getRefinery` | No |
| Factory | `getManufacturer` | No |
| Factory | `getPackager` | No |
| Factory | `getParticle` | No |
| Factory | `getFoundry` | No |
| Factory | `getBelts` | No |
| Factory | `getLifts` | No |
| Factory | `getCables` | No |
| Factory | `getHypertube` | No |
| Factory | `getPipeJunctions` | No |
| Factory | `getPipes` | No |
| Factory | `getPump` | No |
| Factory | `getTrainRails` | No |
| Factory | `getExtractor` | Yes |
| Factory | `getFrackingActivator` | Yes |
| Factory | `getPortal` | No |
| Factory | `getRadarTower` | No |
| Factory | `getResourceSinkBuilding` | No |
| Factory | `getSpaceElevator` | No |
| Factory | `getHUBTerminal` | Yes |
| Factory | `getSwitches` | No |
| Generators | `getGenerators` | No |
| Generators | `getBiomassGenerator` | No |
| Generators | `getCoalGenerator` | No |
| Generators | `getNuclearGenerator` | No |
| Generators | `getFuelGenerator` | No |
| Generators | `getGeothermalGenerator` | No |
| Inventory | `getCloudInv` | No |
| Inventory | `getFluidBuffer` | No |
| Inventory | `getWorldInv` | No |
| Inventory | `getStorageInv` | No |
| Resource Nodes | `getResourceNode` | Yes |
| Resource Nodes | `getResourceGeyser` | Yes |
| Resource Nodes | `getResourceWell` | Yes |
| Session | `getSessionInfo` | Yes |
| Session | `getResearchTrees` | Yes |
| Session | `getPlayer` | Yes |
| Session | `getModList` | No |
| Sink | `getSinkList` | Yes |
| Sink | `getResourceSink` | No |
| Sink | `getExplorationSink` | No |
| Stations | `getDroneStation` | No |
| Stations | `getTrainStation` | No |
| Stations | `getTruckStation` | No |
| Vehicles | `getDrone` | Yes |
| Vehicles | `getExplorer` | Yes |
| Vehicles | `getFactoryCart` | No |
| Vehicles | `getTractor` | No |
| Vehicles | `getTrains` | No |
| Vehicles | `getTruck` | No |
| Vehicles | `getVehiclePaths` | No |
| Vehicles | `getVehicles` | No |
| World | `getCreatures` | No |
| World | `getDoggo` | Yes |
| World | `getDropPod` | Yes |
| World | `getMapMarkers` | No |
| World | `getPowerSlug` | Yes |
| World | `getProdStats` | No |
| World | `getRecipes` | Yes |
| World | `getSchematics` | Yes |
| World | `getTapes` | No |
| World | `getUnlockItems` | Yes |
| World | `getUObjectCount` | No |
| Power | `getPower` | No |
| Power | `getPowerPoles` | No |
| Power | `getPowerUsage` | No |
| Other | `getAll` | Mixed |

### Indexed write endpoints (5)

| Resource | Endpoint | Game Thread per mod table |
|---|---|---|
| Chat | `sendChatMessage` | Yes |
| Factory | `setEnabled` | Yes |
| Factory | `setSwitches` | Yes |
| World | `createPing` | Yes |
| World | `setModSetting` | Yes |

These writes cover chat messages, enabled state of buildings, power switch name/state/priority, world ping and mod setting changes; use explicit scope, audit and safety rules, not unrestricted write via telemetry credential. Additional undocumented endpoint leads exist (source/docs warning); exact version registration remains unverified.

### Current configuration suffixes (24)

Attach correct dedicated prefix only after confirmation. These are suffixes from documentation; one Serial.Autostart row lacks explicit prefix in source and is preserved rather than normalized. Auth tokens, webhook URLs and local paths are sensitive; do not display actual values.

| Documented suffix | Documented serialization lead |
|---|---|
| `General.SplineSampleDistance` | `mFloatValue` |
| `Debug.JSONDebug` | `mIntValue` |
| `uWS.Autostart` | `mIntValue` |
| `uWS.Port` | `mStringValue` |
| `uWS.Root` | `mStringValue` |
| `uWS.AuthenticationToken` | `mStringValue` |
| `uWS.PushCycle` | `mStringValue` |
| `Serial.Port` | `mStringValue` |
| `Serial.BaudRate` | `mStringValue` |
| `Serial.Autostart` | `mIntValue` |
| `Serial.TickDelay` | `mStringValue` |
| `Serial.StackSize` | `mStringValue` |
| `DiscIT.URL` | `mStringValue` |
| `DiscIT.DerailJSON` | `mStringValue` |
| `DiscIT.OutageJSON` | `mStringValue` |
| `DiscIT.PwrUPSJSON` | `mStringValue` |
| `DiscIT.Battery` | `mStringValue` |
| `DiscIT.PlayerOnline` | `mStringValue` |
| `DiscIT.PlayerOffline` | `mStringValue` |
| `DiscIT.ResearchJSON` | `mStringValue` |
| `DiscIT.HardDriveJSON` | `mStringValue` |
| `DiscIT.FlavorTextJSON` | `mStringValue` |
| `DiscIT.Doggo` | `mStringValue` |
| `DiscIT.TrainErrorJSON` | `mStringValue` |

WebSocket subscription/unsubscription, update/push cadence, webhook event notifications (power outage, battery thresholds, train errors, player online/offline, research and other world events), debug dumps and optional ArduinoKit serial transport are separately conditional. Scope all game-state telemetry separately from PSMS host administration; verify payload limits, required authentication, actual availability on selected build, privacy/permission, retries and performance. No optional extension selected.

## Validation boundary

No direct installed 1.2.5.3 server package or CommunityResources API docs, authoritative live command list, complete current settings schema/defaults, actual query packet, TLS handshake, player login, save transfer, mod installation, recovery or performance test. Documentary counts indicate coverage, not tested controls. Validate version-specific unknowns and contradictory examples before designing common API or config model. Preserve all grouped candidates through cross-game comparison and owner review.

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
