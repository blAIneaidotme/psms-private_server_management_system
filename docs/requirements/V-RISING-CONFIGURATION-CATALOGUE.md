# V Rising — versioned configuration and administrative evidence catalogue

**Discovery:** 2026-12-17. **Status:** documentary, independent of future PSMS design and live certification.
Companion: [capability inventory](V-RISING-CAPABILITY-INVENTORY.md). Identifiers, evidence defaults and reported ranges are not an approved PSMS schema or recommended deployment configuration.

## Sources and profile boundaries

Publisher instructions pinned at [StunlockStudios/vrising-dedicated-server-instructions 56a17748f55f4662247b31890fee8f16a8a78720](https://github.com/StunlockStudios/vrising-dedicated-server-instructions/tree/56a17748f55f4662247b31890fee8f16a8a78720). Retrieved all six instructions plus PC/PS5 example download and launch scripts. Community configuration and console metadata pinned at [AudaciousBovine/VRising-Modding-Wiki ef365f233d2515e9d5d0b7c7a469988a1aaf3465](https://github.com/AudaciousBovine/VRising-Modding-Wiki/tree/ef365f233d2515e9d5d0b7c7a469988a1aaf3465). All source rows are evidence, not independent PSMS runtime tests. The wiki's full template, data table and publisher guide differ; precedence and current package support must be confirmed by isolated inspection and execution. No base-game binaries, art, levels, other proprietary game content, third-party DLLs or player data copied.

| Publisher profile | Host-setting documentation rows (nested Rcon leaves included) | Steam branch |
|---|---:|---|
| 1.1.x-pc | 30 | `default` |
| 1.1.x-ps5 | 28 | `ce-1` |
| 1.0.x | 28 | `legacy-1.0.x-pc` |
| 1.0.x-ps5 | 26 | `legacy-1.0.x-ce1` |
| 0.6.x | 23 | `legacy-0.6.x` |
| 0.5.x | 22 | `legacy-0.5.x` |

Current PC and PS5 client-target packages are both Windows dedicated-server executables acquired via SteamCMD app 1829350. The PS5 branch is not a PS5 executable. Different branches/client pools; no crossplay guarantee, no PS3 compatibility. Prior version guides and settings are not silently mixed into a current profile.

## Native configuration layers and launcher

- Install defaults: VRisingServer_Data/StreamingAssets/Settings/ServerHostSettings.json and ServerGameSettings.json. Keep unmodified; later update may replace them. Host/Gameplay JSON are separate; partial local overrides supported. On Windows persistent root defaults to %USERPROFILE%/AppData/LocalLow/Stunlock Studios/VRisingServer; -persistentDataPath chooses a different parent, under which Settings and Saves reside. Per-session JSON in save directories can also change effective config. Preserve save identity and gameplay intent, check conflicts among defaults, local, save-specific, preset/difficulty, environment and CLI.
- Publisher documents env System/User/Process then CLI precedence for host settings. Test exact per-field precedence including duplicate synonyms, clearing a key, nested object merge, invalid JSON, and per-session settings. Example starts set SteamAppId=1604030, -persistentDataPath and -logFile; do not echo credentials or write passwords to Git. One process per instance root and collision-free endpoints.
- PC/PS5 example 02 includes -apiPort, -apiEnabled, -rconExperimentalEnabled, -adminOnlyDebugEvents, -debugEvents beyond explicitly tabulated settings. They are publisher example leads, not fully documented endpoint, command or safety contracts. The PS5 example omits Steam list/VAC flags. Actual meaning of -debugEvents vs DisableDebugEvents and alias behavior requires test.
- Default and difficulty presets in VRisingServer_Data/StreamingAssets/GameSettingPresets and GameDifficultyPresets respectively. StandardPvE, StandardPvP mentioned; Difficulty_Easy, Difficulty_Normal, Difficulty_Brutal documented. Discover exact installed preset filenames, official vs custom rules, time-limited PvP/raid, duo/clan/team variations, actual precedence. Empty GameSettingsPreset and no override gameplay file are essential to preserving imported session rules per publisher. Do not apply a preset over a save by default.

### 30 publisher-documented 1.1.x PC host fields and override spellings

| Field | Type | Environment / CLI |
|---|---|---|
| `Name` | text | `VR_NAME=<name>`, `VR_SERVER_NAME=<name>`, `-serverName <name>` |
| `Description` | text | `VR_DESCRIPTION=<description>`, `-description <description>` |
| `Port` | number | `VR_GAME_PORT=<port>`, `-serverPort <port>` (deprecated), `-gamePort <port>` |
| `QueryPort` | number | `VR_QUERY_PORT=<port>`, `-queryPort <port>` |
| `Address` | text | `VR_ADDRESS=<address>`, `VR_BIND_ADDRESS=<address>`, `-address <address>`, `-bindAddress <address>` |
| `HideIPAddress` | boolean | `VR_HIDEIPADDRESS=<value>`, `VR_HIDE_IP_ADDRESS=<value>`, `-hideIpAddress <value>` |
| `MaxConnectedUsers` | number | `VR_MAX_USERS=<number>`, `-maxConnectedUsers <number>` (deprecated), `-maxUsers <number>` |
| `MaxConnectedAdmins` | number | `VR_MAX_ADMINS=<number>`, `-maxConnectedAdmins <number>` (deprecated), `-maxAdmins <number>` |
| `ServerFps` | number | `VR_FPS=<fps>`, `VR_TARGET_FPS=<fps>`, `-fps <fps>`, `-targetFps <fps>`, `-serverFps <fps>` |
| `LowerFPSWhenEmpty` | boolean | `VR_LOWER_FPS_WHEN_EMPTY=<value>`, `-lowerFPSWhenEmpty <value>` |
| `LowerFPSWhenEmptyValue` | number | `VR_LOWER_FPS_WHEN_EMPTY_VALUE=<value>`, `-lowerFPSWhenEmptyValue <value>` |
| `Password` | text | `VR_PASSWORD=<password>`, `-password "<password>"` |
| `Secure` | boolean | `VR_SECURE=<value>`, `-secure <value>`, `-enableSecure`, `-disableSecure` |
| `ListOnEOS` | boolean | `VR_LIST_ON_EOS=<value>`, `-listOnEOS <value>` |
| `ListOnSteam` | boolean | `VR_LIST_ON_STEAM=<value>`, `-listOnSteam <value>` |
| `GameSettingsPreset` | text | `VR_PRESET=<preset>`, `-preset <preset>` |
| `GameDifficultyPreset` | text | `VR_DIFFICULTY_PRESET=<preset>`, `-difficultyPreset <preset>` |
| `SaveName` | text | `VR_SAVE_NAME=<name>`, `-serverSaveName <name>` (deprecated), `-saveName <name>` |
| `AutoSaveCount` | number | `VR_SAVE_COUNT=<number>`, `-saveCount <number>` |
| `AutoSaveInterval` | number | `VR_SAVE_INTERVAL=<number>`, `-saveInterval <number>` |
| `AutoSaveSmartKeep` | string | `VR_AUTOSAVESMARTKEEP=<string>`, `-saveSmartKeep <string>` |
| `LanMode` | boolean | `VR_LAN_MODE=<value>`, `-lanMode <value>`, `-lan`, `-enableLanMode`, `-disableLanMode` |
| `ResetDaysInterval` | number | `VR_RESET_DAYS_INTERVAL=<value>`, `-resetDaysInterval <value>` |
| `DayOfReset` | enum | `VR_DAY_OF_RESET=<value>`, `-dayOfReset <value>` |
| `SafeReconnectTime` | number | `VR_SAFERECONNECTTIME=<value>`, `VR_SAFE_RECONNECT_TIME=<value>`, `-safeReconnectTime <value>` |
| `SafeReconnectSlots` | number | `VR_SAFERECONNECTSLOTS=<value>`, `VR_SAFE_RECONNECT_SLOTS=<value>`, `-safeReconnectSlots <value>` |
| `Rcon.Enabled` | boolean | `VR_RCON_ENABLED=<value>`, `-rconEnabled <value>`, `-enableRcon`, `-disableRcon` |
| `Rcon.Port` | number | `VR_RCON_PORT=<port>`, `-rconPort <port>` |
| `Rcon.Password` | text | `VR_RCON_PASSWORD="<password>"`, `-rconPassword "<password>"` |
| `Rcon.BindAddress` | text | `VR_RCON_BIND_ADDRESS="<address>"`, `-rconBindAddress "<address>"` |

PS5 current guide documents 28 of those fields (Secure and ListOnSteam absent); legacy 1.0 predates reconnect fields. 0.5 used ListOnMasterServer rather than current directory switches; do not assume same semantics. Defaults in publisher examples are illustrative, not installed effective values.

## Community host field index — 88 rows

[Source data](https://github.com/AudaciousBovine/VRising-Modding-Wiki/blob/ef365f233d2515e9d5d0b7c7a469988a1aaf3465/_data/serverHostSettings.json). 35 non-hidden and 53 hidden rows in this reference. "Visible" only means not hidden by the reference, not confirmed publisher support. Defaults/ranges are reported, not verified or recommendations. e.g. 9876/9877 common default UDP ports, 25575 TCP RCON, 9090 HTTP, 40 player slots, 4 reserved admin slots, 30 FPS. Publisher maximum 128 connected users is technical bound, not measured capacity. Port examples 27015/27016 are alternatives. API.* appears in launcher example/data; do not assume REST actions or authentication. Hidden or security-sensitive fields must be separately gated (debug, authentication, always-admin, persistence override, remote ACL URLs, analytics and experimental commands).

| Section | JSON path | Type | Reported default | Range/enum | Evidence |
|---|---|---|---|---|---|
| General | `Name` | string | `V Rising Server` | — | publisher table + wiki |
| General | `Description` | string | `(empty)` | — | publisher table + wiki |
| General | `Port` | int | `9876` | — | publisher table + wiki |
| General | `QueryPort` | int | `9877` | — | publisher table + wiki |
| General | `Address` | string | `(empty)` | — | publisher table + wiki |
| General | `FallbackPort` | int | `9878` | — | wiki hidden |
| General | `HideIPAddress` | bool | `false` | — | publisher table + wiki |
| General | `MaxConnectedUsers` | int | `40` | 1 to 128 | publisher table + wiki |
| General | `MaxConnectedAdmins` | int | `4` | 1 to 4 | publisher table + wiki |
| General | `MinFreeSlotsNeededForNewUsers` | int | `0` | — | wiki hidden |
| General | `ServerFps` | int | `30` | 1 to 60 | publisher table + wiki |
| General | `AIUpdatesPerFrame` | int | `200` | — | wiki hidden |
| General | `LowerFPSWhenEmpty` | bool | `false` | — | publisher table + wiki |
| General | `LowerFPSWhenEmptyValue` | int | `1` | — | publisher table + wiki |
| General | `Password` | string | `(empty)` | — | publisher table + wiki |
| General | `Secure` | bool | `true` | — | publisher table + wiki |
| General | `Authenticate` | bool | `true` | — | wiki hidden |
| General | `ListOnSteam` | bool | `false` | — | publisher table + wiki |
| General | `ListOnEOS` | bool | `false` | — | publisher table + wiki |
| General | `EosLogLevel` | int | `-1` | — | wiki hidden |
| General | `PrivateGame` | bool | `false` | — | wiki hidden |
| General | `LanMode` | bool | `false` | — | publisher table + wiki |
| General | `SaveName` | string | `world1` | — | publisher table + wiki |
| General | `SaveFileName` | string | `(empty)` | — | wiki hidden |
| General | `AutoSaveCount` | int | `10` | — | publisher table + wiki |
| General | `AutoSaveInterval` | int | `120` | — | publisher table + wiki |
| General | `AutoSaveIntervalVariance` | int | `0` | — | wiki hidden |
| General | `AutoSaveSmartKeep` | string | `(empty)` | — | publisher table + wiki |
| General | `CompressSaveFiles` | bool | `true` | — | wiki/reference |
| General | `GameSettingsPreset` | string | `(empty)` | — | publisher table + wiki |
| General | `GameDifficultyPreset` | string | `(empty)` | — | publisher table + wiki |
| General | `ServerBranch` | string | `(empty)` | — | wiki hidden |
| General | `ResetDaysInterval` | int | `0` | — | publisher table + wiki |
| General | `DayOfReset` | enum | `-1` | `Any (-1)`, `Sunday (0)`, `Monday (1)`, `Tuesday (2)`, `Wednesday (3)`, `Thursday (4)`, `Friday (5)`, `Saturday (6)` | publisher table + wiki |
| General | `DisableAfterReset` | bool | `false` | — | wiki hidden |
| General | `SafeReconnectTime` | int | `300` | — | publisher table + wiki |
| General | `SafeReconnectSlots` | int | `10` | — | publisher table + wiki |
| General | `ConnectionQueueEnabled` | bool | `false` | — | wiki hidden |
| General | `ConnectionQueueMaxUsers` | int | `128` | — | wiki hidden |
| General | `ConnectionQueueSyncInterval` | float | `3.0` | — | wiki hidden |
| General | `AdminOnlyDebugEvents` | bool | `true` | — | wiki/reference |
| General | `DisableDebugEvents` | bool | `false` | — | wiki/reference |
| General | `EveryoneIsAdmin` | bool | `false` | — | wiki hidden |
| General | `EnableDangerousDebugEvents` | bool | `false` | — | wiki hidden |
| General | `GiveStarterItems` | bool | `false` | — | wiki hidden |
| General | `RemoteBansURL` | string | `(empty)` | — | wiki hidden |
| General | `RemoteTempBansURL` | string | `(empty)` | — | wiki hidden |
| General | `RemoteAdminsURL` | string | `(empty)` | — | wiki hidden |
| General | `RemoteChatMutesURL` | string | `(empty)` | — | wiki hidden |
| General | `RemoteVoiceMutesURL` | string | `(empty)` | — | wiki hidden |
| General | `UseTeleportPlayersOutOfCollisionFix` | bool | `true` | — | wiki hidden |
| General | `UTCOffset` | int | `-2147483648` | — | wiki hidden |
| AFK Kick | `AFKKickType` | enum | `0` | `0 (Disabled)`, `1 (Enabled)`, `2 (EnabledWhenPlayerRatioReached)` | wiki hidden |
| AFK Kick | `AFKKickDuration` | int | `1` | — | wiki hidden |
| AFK Kick | `AFKKickWarningDuration` | int | `14` | — | wiki hidden |
| AFK Kick | `AFKKickPlayerRatio` | float | `0.5` | 0.1 to 1 | wiki hidden |
| Logging | `LogAllNetworkEvents` | bool | `false` | — | wiki hidden |
| Logging | `LogAdminEvents` | bool | `true` | — | wiki hidden |
| Logging | `LogDebugEvents` | bool | `true` | — | wiki hidden |
| Persistence | `RunPersistenceTestsOnSave` | bool | `false` | — | wiki hidden |
| Persistence | `DumpPersistenceSummaryOnSave` | bool | `false` | — | wiki hidden |
| Persistence | `StorePersistenceDebugData` | bool | `false` | — | wiki hidden |
| Persistence | `PersistenceVersionOverride` | int | `-1` | — | wiki hidden |
| Persistence | `ServerStartTimeOffset` | float | `0.0` | — | wiki hidden |
| Persistence | `TrackArchetypeCreationsOnStartup` | bool | `false` | — | wiki hidden |
| Analytics | `EnableBacktraceANR` | bool | `false` | — | wiki hidden |
| Analytics | `AnalyticsEnabled` | bool | `true` | — | wiki hidden |
| Analytics | `AnalyticsEnvironment` | string | `prod` | — | wiki hidden |
| Analytics | `AnalyticsDebug` | bool | `false` | — | wiki hidden |
| Analytics | `ActionRecordsEnabled` | bool | `false` | — | wiki hidden |
| Analytics | `UseDoubleTransportLayer` | bool | `true` | — | wiki hidden |
| RCON | `Rcon.Enabled` | bool | `false` | — | publisher table + wiki |
| RCON | `Rcon.Port` | int | `25575` | — | publisher table + wiki |
| RCON | `Rcon.Password` | string | `(empty)` | — | publisher table + wiki |
| RCON | `Rcon.BindAddress` | string | `(empty)` | — | publisher table + wiki |
| RCON | `Rcon.TimeoutSeconds` | int | `300` | — | wiki hidden |
| RCON | `Rcon.MaxPasswordTries` | int | `99` | — | wiki hidden |
| RCON | `Rcon.BanMinutes` | int | `0` | — | wiki hidden |
| RCON | `Rcon.SendAuthImmediately` | bool | `true` | — | wiki hidden |
| RCON | `Rcon.MaxConnectionsPerIp` | int | `20` | — | wiki hidden |
| RCON | `Rcon.MaxConnections` | int | `20` | — | wiki hidden |
| RCON | `Rcon.ExperimentalCommandsEnabled` | bool | `false` | — | wiki hidden |
| API | `API.Enabled` | bool | `false` | — | wiki/reference |
| API | `API.BindAddress` | string | `*` | — | wiki/reference |
| API | `API.BindPort` | int | `9090` | — | wiki/reference |
| API | `API.BasePath` | string | `/` | — | wiki/reference |
| API | `API.AccessList` | string | `(empty)` | — | wiki/reference |
| API | `API.PrometheusDelay` | int | `30` | — | wiki/reference |

Important constraints:
- Save compression can trade greater disk occupancy for less save CPU/latency; publisher [connection troubleshooting](https://guides.playvrising.com/hc/en-us/articles/28588754887965-How-to-Resolve-Frequent-Connection-and-Rubberbanding-Issues) documents this option. Never assume identical .save/.save.gz handling across versions.
- `ResetDaysInterval` defaults to disabled (0). `DayOfReset` uses Any or weekday. Reset occurs when loading at startup if elapsed-time and weekday conditions match; previous save is backed up per guide. Hidden `DisableAfterReset` lead: don't enable/reset or automatically restart after an unexpected wipe. Preflight StartDate and clock, reset policy, backup, progress implications and player notification; exact timezone/DST behavior unverified.
- Native smart retention: comma-separated age-window triplets A:B:C (minutes, number of newest, number of oldest), nonoverlapping windows relative to now. At each save, apply smart buckets then delete oldest until AutoSaveCount cap is satisfied. One official example has a comma where a colon should be used; source's canonical syntax and later examples indicate colon. Test empty, invalid, overlapping/nonmonotonic, cap conflicts, age gaps, extreme ranges, clock jumps and failed write before authorizing pruning. Retention is not external backup.
- Host query/game UDP separate; RCON TCP independent bind and password, API TCP independent bind/access list. Empty API list and wildcard bind reported as unrestricted; no public management port or default credential. Remote lists/analytics/Vivox require external communications and privacy authorization. Debug and persistence fields are research-only; never bypass authentication, authorization or integrity checks.
- AFK fields and reconnect/queue semantics are independent; unusual AFK defaults/units in community data need exact runtime check. Do not expose or enact unverified internal controls.

## Gameplay setting index — 162 community records, 19 sections

[Source structured data](https://github.com/AudaciousBovine/VRising-Modding-Wiki/blob/ef365f233d2515e9d5d0b7c7a469988a1aaf3465/_data/serverGameSettings.json) and [full template](https://github.com/AudaciousBovine/VRising-Modding-Wiki/blob/ef365f233d2515e9d5d0b7c7a469988a1aaf3465/user/game-settings-template.md). JSON path for HeartLimits explicitly normalized to CastleStatModifiers_Global.HeartLimits, based on nested template. Source defaults and enum identifiers/numeric encodings are version-dependent and may not be accepted in both forms. No assumed hot reload, no forced existing-world mutation. Values/ranges absent in source remain unknown rather than invented.

### Game Mode (9)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `GameDifficulty` | enum | `Normal` | `Relaxed (0)`, `Normal (1)`, `Hard (2)` |
| `GameModeType` | enum | `PvP` | `PvE (0)`, `PvP (1)` |
| `PlayerDamageMode` | enum | `Always` | `Always (0)`, `TimeRestricted (1)` |
| `CastleDamageMode` | enum | `Never` | `Never (0)`, `Always (1)`, `TimeRestricted (2)` |
| `CastleHeartDamageMode` | enum | `CanBeDestroyedByPlayers` | `CanBeDestroyedOnlyWhenDecaying (0)`, `CanBeDestroyedByPlayers (1)`, `CanBeSeizedOrDestroyedByPlayers (2)` |
| `SiegeWeaponHealth` | enum | `Normal` | `VeryLow (0) - 750`, `Low (1) - 1000`, `Normal (2) - 1250`, `High (3) - 1750`, `VeryHigh (4) - 2500`, `MegaHigh (5) - 3250`, `UltraHigh (6) - 4000`, `CrazyHigh (7) - 5000`, `Max (8) - 7500` |
| `PvPProtectionMode` | enum | `Medium` | `Disabled (0)`, `VeryShort (1) - 900s`, `Short (2) - 1800s`, `Medium (3) - 3600s`, `Long (4) - 7200s` |
| `DeathContainerPermission` | enum | `Anyone` | `Anyone (0)`, `ClanMembers (1)`, `OnlySelf (2)` |
| `RelicSpawnType` | enum | `Unique` | `Unique (0)`, `Plentiful (1)` |

### Player Interaction (12)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `AllowGlobalChat` | bool | `true` | — |
| `AllWaypointsUnlocked` | bool | `false` | — |
| `CanLootEnemyContainers` | bool | `true` | — |
| `BloodBoundEquipment` | bool | `true` | — |
| `TeleportBoundItems` | bool | `true` | — |
| `BatBoundItems` | bool | `true` | — |
| `BatBoundShards` | bool | `true` | — |
| `ClanSize` | int | `4` | 1 to 50 |
| `WeaponSlots` | int | `8` | 0 to 8 |
| `FreeCastleRaid` | bool | `false` | — |
| `FreeCastleClaim` | bool | `false` | — |
| `FreeCastleDestroy` | bool | `false` | — |

### Inactivity / Disconnect (8)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `InactivityKillEnabled` | bool | `true` | — |
| `InactivityKillTimeMin` | int | `3600` | — |
| `InactivityKillTimeMax` | int | `604800` | — |
| `InactivityKillSafeTimeAddition` | int | `172800` | — |
| `InactivityKillTimerMaxItemLevel` | int | `84` | 0 to 255 |
| `DisableDisconnectedDeadEnabled` | bool | `true` | — |
| `DisableDisconnectedDeadTimer` | int | `60` | — |
| `DisconnectedSunImmunityTime` | float | `300.0` | 0 to 3600 |

### Drops / Resources (8)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `InventoryStacksModifier` | float | `1.0` | 0.25 to 3 |
| `DropTableModifier_General` | float | `1.0` | 0.25 to 3 |
| `DropTableModifier_Missions` | float | `1.0` | 0.25 to 3 |
| `DropTableModifier_StygianShards` | float | `1.0` | 0.25 to 3 |
| `SoulShard_DurabilityLossRate` | float | `1.0` | 0 to 3 |
| `MaterialYieldModifier_Global` | float | `1.0` | 0.25 to 3 |
| `BloodEssenceYieldModifier` | float | `1.0` | 0.25 to 3 |
| `PvPVampireRespawnModifier` | float | `1.0` | 0 to 3 |

### Player Stats (5)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `BloodDrainModifier` | float | `1.0` | 0 to 3 |
| `GarlicAreaStrengthModifier` | float | `1.0` | 0 to 3 |
| `HolyAreaStrengthModifier` | float | `1.0` | 0 to 3 |
| `SilverStrengthModifier` | float | `1.0` | 0 to 3 |
| `SunDamageModifier` | float | `1.0` | 0 to 3 |

### Death / Durability (3)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `DurabilityDrainModifier` | float | `1.0` | 0 to 3 |
| `Death_DurabilityFactorLoss` | float | `0.125` | 0 to 1.0 |
| `Death_DurabilityLossFactorAsResources` | float | `1.0` | 0 to 1.0 |

### Starting Character (5)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `StartingProgressionLevel` | int | `0` | 0 to 255 |
| `StarterEquipmentId` | int | `0` | — |
| `StarterResourcesId` | int | `0` | — |
| `UnlockedAchievements` | array | `[]` | — |
| `UnlockedResearchs` | array | `[]` | — |

### Building / Crafting (9)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `BuildCostModifier` | float | `1.0` | 0 to 3 |
| `RecipeCostModifier` | float | `1.0` | 0 to 3 |
| `CraftRateModifier` | float | `1.0` | 0.25 to 6 |
| `ResearchCostModifier` | float | `1.0` | 0 to 3 |
| `RefinementCostModifier` | float | `1.0` | 0 to 6 |
| `RefinementRateModifier` | float | `1.0` | 0.25 to 6 |
| `DismantleResourceModifier` | float | `1.0` | 0 to 1 |
| `ServantConvertRateModifier` | float | `1.0` | 0.25 to 6 |
| `RepairCostModifier` | float | `1.0` | 0 to 3 |

### Castle / Siege / Raid (11)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `CastleDecayRateModifier` | float | `1.0` | 0 to 3 |
| `CastleBloodEssenceDrainModifier` | float | `1.0` | 0.01 to 3 |
| `CastleSiegeTimer` | float | `420` | 60 to 1800 |
| `CastleUnderAttackTimer` | float | `60` | 0 to 60 |
| `CastleRaidTimer` | float | `600` | 60 to 3600 |
| `CastleRaidProtectionTime` | float | `1800` | 0 to 604800 |
| `CastleExposedFreeClaimTimer` | float | `300` | 0 to 3600 |
| `CastleRelocationEnabled` | bool | `true` | — |
| `CastleRelocationCooldown` | float | `10800` | 0 to 2592000 |
| `AnnounceSiegeWeaponSpawn` | bool | `true` | — |
| `ShowSiegeWeaponMapIcon` | bool | `false` | — |

### Game Time / Day Cycle (8)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `GameTimeModifiers.DayDurationInSeconds` | float | `1080` | 60 to 86400 |
| `GameTimeModifiers.DayStartHour` | int | `9` | 0 to 23 |
| `GameTimeModifiers.DayStartMinute` | int | `0` | 0 to 59 |
| `GameTimeModifiers.DayEndHour` | int | `17` | 0 to 23 |
| `GameTimeModifiers.DayEndMinute` | int | `0` | 0 to 59 |
| `GameTimeModifiers.BloodMoonFrequency_Min` | int | `10` | 1 to 255 |
| `GameTimeModifiers.BloodMoonFrequency_Max` | int | `18` | 1 to 255 |
| `GameTimeModifiers.BloodMoonBuff` | float | `0.2` | 0 to 1 |

### Vampire Stat Modifiers (6)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `VampireStatModifiers.MaxHealthModifier` | float | `1.0` | 0.01 to 10 |
| `VampireStatModifiers.PhysicalPowerModifier` | float | `1.0` | 0.01 to 10 |
| `VampireStatModifiers.SpellPowerModifier` | float | `1.0` | 0.01 to 10 |
| `VampireStatModifiers.ResourcePowerModifier` | float | `1.0` | 0.01 to 10 |
| `VampireStatModifiers.DamageReceivedModifier` | float | `1.0` | — |
| `VampireStatModifiers.ReviveCancelDelay` | float | `5.0` | — |

### Unit Stat Modifiers (6)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `UnitStatModifiers_Global.MaxHealthModifier` | float | `1.0` | 0.01 to 10 |
| `UnitStatModifiers_Global.PowerModifier` | float | `1.0` | 0.01 to 10 |
| `UnitStatModifiers_Global.LevelIncrease` | int | `0` | 0 to 100 |
| `UnitStatModifiers_VBlood.MaxHealthModifier` | float | `1.0` | 0.01 to 10 |
| `UnitStatModifiers_VBlood.PowerModifier` | float | `1.0` | 0.01 to 10 |
| `UnitStatModifiers_VBlood.LevelIncrease` | int | `0` | 0 to 100 |

### Equipment Stat Modifiers (5)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `EquipmentStatModifiers_Global.MaxHealthModifier` | float | `1.0` | 0.01 to 10 |
| `EquipmentStatModifiers_Global.ResourceYieldModifier` | float | `1.0` | 0.01 to 10 |
| `EquipmentStatModifiers_Global.PhysicalPowerModifier` | float | `1.0` | 0.01 to 10 |
| `EquipmentStatModifiers_Global.SpellPowerModifier` | float | `1.0` | 0.01 to 10 |
| `EquipmentStatModifiers_Global.MovementSpeedModifier` | float | `1.0` | 0.01 to 10 |

### Castle Stat Modifiers (12)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `CastleStatModifiers_Global.TickPeriod` | float | `5` | 0.1 to 600 |
| `CastleStatModifiers_Global.SafetyBoxLimit` | int | `1` | 0 to 255 |
| `CastleStatModifiers_Global.EyeStructuresLimit` | int | `1` | 0 to 255 |
| `CastleStatModifiers_Global.TombLimit` | int | `12` | 1 to 255 |
| `CastleStatModifiers_Global.VerminNestLimit` | int | `4` | 1 to 255 |
| `CastleStatModifiers_Global.PrisonCellLimit` | int | `16` | 1 to 255 |
| `CastleStatModifiers_Global.CastleLimit` | int | `2` | 1 to 255 |
| `CastleStatModifiers_Global.CastleHeartLimitType` | enum | `User` | `User (0)`, `Clan (1)` |
| `CastleStatModifiers_Global.NetherGateLimit` | int | `1` | 0 to 255 |
| `CastleStatModifiers_Global.ThroneOfDarknessLimit` | int | `1` | 0 to 255 |
| `CastleStatModifiers_Global.ArenaStationLimit` | int | `5` | 0 to 255 |
| `CastleStatModifiers_Global.RoutingStationLimit` | int | `10` | 0 to 255 |

### Castle Heart Limits (15)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `CastleStatModifiers_Global.HeartLimits.Level1.FloorLimit` | int | `50` | 9 to 800 |
| `CastleStatModifiers_Global.HeartLimits.Level1.ServantLimit` | int | `4` | 1 to 35 |
| `CastleStatModifiers_Global.HeartLimits.Level1.HeightLimit` | int | `3` | 1 to 255 |
| `CastleStatModifiers_Global.HeartLimits.Level2.FloorLimit` | int | `140` | 9 to 800 |
| `CastleStatModifiers_Global.HeartLimits.Level2.ServantLimit` | int | `5` | 1 to 35 |
| `CastleStatModifiers_Global.HeartLimits.Level2.HeightLimit` | int | `3` | 1 to 255 |
| `CastleStatModifiers_Global.HeartLimits.Level3.FloorLimit` | int | `240` | 9 to 800 |
| `CastleStatModifiers_Global.HeartLimits.Level3.ServantLimit` | int | `6` | 1 to 35 |
| `CastleStatModifiers_Global.HeartLimits.Level3.HeightLimit` | int | `3` | 1 to 255 |
| `CastleStatModifiers_Global.HeartLimits.Level4.FloorLimit` | int | `360` | 9 to 800 |
| `CastleStatModifiers_Global.HeartLimits.Level4.ServantLimit` | int | `7` | 1 to 35 |
| `CastleStatModifiers_Global.HeartLimits.Level4.HeightLimit` | int | `3` | 1 to 255 |
| `CastleStatModifiers_Global.HeartLimits.Level5.FloorLimit` | int | `550` | 9 to 800 |
| `CastleStatModifiers_Global.HeartLimits.Level5.ServantLimit` | int | `8` | 1 to 35 |
| `CastleStatModifiers_Global.HeartLimits.Level5.HeightLimit` | int | `3` | 1 to 255 |

### PvP Scheduling (17)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `PlayerInteractionSettings.TimeZone` | string | `Local` | — |
| `PlayerInteractionSettings.VSPlayerWeekdayTime.StartHour` | int | `17` | 1 to 23 |
| `PlayerInteractionSettings.VSPlayerWeekdayTime.StartMinute` | int | `0` | 0 to 59 |
| `PlayerInteractionSettings.VSPlayerWeekdayTime.EndHour` | int | `23` | 1 to 23 |
| `PlayerInteractionSettings.VSPlayerWeekdayTime.EndMinute` | int | `0` | 0 to 59 |
| `PlayerInteractionSettings.VSPlayerWeekendTime.StartHour` | int | `17` | 1 to 23 |
| `PlayerInteractionSettings.VSPlayerWeekendTime.StartMinute` | int | `0` | 0 to 59 |
| `PlayerInteractionSettings.VSPlayerWeekendTime.EndHour` | int | `23` | 1 to 23 |
| `PlayerInteractionSettings.VSPlayerWeekendTime.EndMinute` | int | `0` | 0 to 59 |
| `PlayerInteractionSettings.VSCastleWeekdayTime.StartHour` | int | `17` | 1 to 23 |
| `PlayerInteractionSettings.VSCastleWeekdayTime.StartMinute` | int | `0` | 0 to 59 |
| `PlayerInteractionSettings.VSCastleWeekdayTime.EndHour` | int | `23` | 1 to 23 |
| `PlayerInteractionSettings.VSCastleWeekdayTime.EndMinute` | int | `0` | 0 to 59 |
| `PlayerInteractionSettings.VSCastleWeekendTime.StartHour` | int | `17` | 1 to 23 |
| `PlayerInteractionSettings.VSCastleWeekendTime.StartMinute` | int | `0` | 0 to 59 |
| `PlayerInteractionSettings.VSCastleWeekendTime.EndHour` | int | `23` | 1 to 23 |
| `PlayerInteractionSettings.VSCastleWeekendTime.EndMinute` | int | `0` | 0 to 59 |

### Trader Modifiers (3)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `TraderModifiers.StockModifier` | float | `1.0` | 0.25 to 10 |
| `TraderModifiers.PriceModifier` | float | `1.0` | 0.25 to 10 |
| `TraderModifiers.RestockTimerModifier` | float | `1.0` | 0.25 to 10 |

### War Event (Incursion) Settings (19)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `WarEventGameSettings.Interval` | int | `1` | 0 to 7 |
| `WarEventGameSettings.MajorDuration` | int | `1` | 0 to 7 |
| `WarEventGameSettings.MinorDuration` | int | `1` | 0 to 7 |
| `WarEventGameSettings.WeekdayTime.StartHour` | int | `0` | 1 to 23 |
| `WarEventGameSettings.WeekdayTime.StartMinute` | int | `0` | 0 to 59 |
| `WarEventGameSettings.WeekdayTime.EndHour` | int | `23` | 1 to 23 |
| `WarEventGameSettings.WeekdayTime.EndMinute` | int | `59` | 0 to 59 |
| `WarEventGameSettings.WeekendTime.StartHour` | int | `0` | 1 to 23 |
| `WarEventGameSettings.WeekendTime.StartMinute` | int | `0` | 0 to 59 |
| `WarEventGameSettings.WeekendTime.EndHour` | int | `23` | 1 to 23 |
| `WarEventGameSettings.WeekendTime.EndMinute` | int | `59` | 0 to 59 |
| `WarEventGameSettings.ScalingPlayers1.PointsModifier` | float | `1.0` | 0.01 to 100 |
| `WarEventGameSettings.ScalingPlayers1.DropModifier` | float | `1.0` | 0.01 to 100 |
| `WarEventGameSettings.ScalingPlayers2.PointsModifier` | float | `0.5` | 0.01 to 100 |
| `WarEventGameSettings.ScalingPlayers2.DropModifier` | float | `0.5` | 0.01 to 100 |
| `WarEventGameSettings.ScalingPlayers3.PointsModifier` | float | `0.25` | 0.01 to 100 |
| `WarEventGameSettings.ScalingPlayers3.DropModifier` | float | `0.25` | 0.01 to 100 |
| `WarEventGameSettings.ScalingPlayers4.PointsModifier` | float | `0.25` | 0.01 to 100 |
| `WarEventGameSettings.ScalingPlayers4.DropModifier` | float | `0.25` | 0.01 to 100 |

### VBlood Unit Settings (1)

| JSON path | Type | Reported default | Range/enum |
|---|---|---|---|
| `VBloodUnitSettings` | array | `[]` | — |

### Gameplay evidence discrepancies and array semantics

Full template yields 167 leaf paths (arrays counted once), including all 162 index paths and five additional template-only candidates: JournalVBloodSourceUnitMaxDistance, CastleMinimumDistanceInFloors, ResearchTimeModifier, VampireStatModifiers.SiegePowerModifier, EquipmentStatModifiers_Global.SiegePowerModifier. Preserve these as unresolved schema leads, not five certified controls. Example arrays in template are intentionally nonempty; source index default arrays are empty. Do not use example values as standard defaults. Validate applied JSON via actual installed schema, logs and game behavior.

- VBloodUnitSettings array entries: UnitId (integer version-specific game identifier), UnitLevel (reported 0–255), DefaultUnlocked (boolean). Community reference lists 64 boss-ID entries; level applies after respawn, default unlock applies to new characters. Keep references to upstream ID table rather than copying game content.
- UnlockedAchievements (30 listed journal progression identifiers) and UnlockedResearchs (3 listed tier bundle identifiers; original spelling): reported character-creation-only. Empty vs absent and existing characters' effects must be validated; no platform achievement bypass.
- Difficulty presets vs GameDifficulty, PvP mode vs time restrictions, castle damage vs heart destruction/seizure, player/raid windows vs timezone, inactivity vs disconnect immunity, territory/clan castle limits, level-specific floor/height/servant caps, teleport/bat restrictions vs carried items, starter equipment/resources/arrays vs progression are coupled rules. Reject unsupported combinations, distinguish rules from saved state and explicit destructive ownership changes.
- Nested structures must preserve numeric/boolean types, enum case, path, unknown values; no fabricated missing fields. Template/index names and defaults can conflict with active build. Report desired vs effective and world-bound state.

## Native RCON — ten official commands

Publisher documents a restricted Source RCON interface, not all console commands. Nonempty RCON password required; separately bound TCP listener; use protected network, authenticate, don't log password or silently clear game password, and confirm actual command replies and durable state. PC and PS5 instructions contain the same ten rows.

| Command | Purpose / limit |
|---|---|
| help | Discover supported commands or details |
| announce | Broadcast free-form server message |
| announcerestart | Localized restart warning with minutes |
| shutdown | Schedule stop; message times and message, verify exact syntax and completion |
| cancelshutdown | Abort scheduled stop, optional message |
| name | Runtime advertised name; verify persistence |
| description | Runtime description; verify persistence |
| password | Set/change/clear game access secret; verify persistence and explicit authorization |
| version | Read version |
| time | Read server time |

No documented stable RCON save, roster, kick, ban, arbitrary console, or restart command. `-rconExperimentalEnabled` / Rcon.ExperimentalCommandsEnabled: experimental lead, query live help only in an approved test. Do not equate shutdown scheduling with completed save/exit, restart with wipe, or RCON with client console. HTTP API enablement and metrics interval evidenced but route inventory, payload, auth, availability and mutation support are not established. Do not implement guessed endpoints.

## Native client console — community metadata index (196 unique names)

[Console metadata](https://github.com/AudaciousBovine/VRising-Modding-Wiki/blob/ef365f233d2515e9d5d0b7c7a469988a1aaf3465/_data/consoleCommands.json). 180 General, 9 Console, 5 PlayerPrefs, 2 Steam. 86 client scope, 77 both, 33 unknown. 113 visible and 83 hidden (81 IfNotLive, 2 Never). User-tag counts Admin 72, Player 124 vs admin boolean 42 true/154 false; conflicting metadata is **not authority**. Preserve both; no promotion of hidden or client commands to remote execution. Publisher PC guide confirms adminauth, banuser, bancharacter, banned, unban, kick. One Steam ID per line in Settings/adminlist.txt; user authenticates in session. banlist.txt updated by bans, manual edit supported. No PS5 console parity established. Community temp bans/mutes, trigger save, list users, debug, game mutations are distinct leads, permission and build validation pending. Never expose arbitrary command execution by default, or accept client-player/administrator tags as PSMS privileges.

| Name | Scope in reference | User tag | Admin flag | Visibility | Arg count |
|---|---|---|---|---|---:|
| `AddTime` | client | Admin | true | Always | 1 |
| `AdminAuth` | client | Player | false | Always | 0 |
| `AdminDeAuth` | client | Admin | true | Always | 0 |
| `AdminOnlyDebugEvents` | client | Admin | true | Always | 1 |
| `ApplyWeaponCoating` | unknown | Admin | false | Always | 2 |
| `archetypecreationtracking` | both | Player | false | IfNotLive | 2 |
| `AutoRotateCamera` | client | Player | false | IfNotLive | 1 |
| `BanCharacter` | client | Admin | true | Always | 1 |
| `BanCharacterTemp` | client | Admin | true | Always | 3 |
| `Banned` | client | Admin | true | Always | 0 |
| `BanUser` | client | Admin | true | Always | 1 |
| `BanUserTemp` | client | Admin | true | Always | 3 |
| `BlockUnloadRequestsWhileLoading` | client | Player | false | Never | 1 |
| `BurstEnabled` | both | Player | false | IfNotLive | 1 |
| `CastleHeartEvent` | client | Admin | true | Always | 3 |
| `ChangeDurability` | client | Admin | true | Always | 2 |
| `ChangeHealthOfClosestToMouse` | client | Admin | true | Always | 1 |
| `ClanAccept` | client | Player | false | Always | 0 |
| `ClanDecline` | client | Player | false | Always | 0 |
| `ClanInvite` | client | Player | false | Always | 1 |
| `ClanLeave` | client | Player | false | Always | 0 |
| `ClientBuildingDebugging` | client | Player | false | IfNotLive | 1 |
| `CompleteCurrentJournalQuest` | client | Admin | true | Always | 1 |
| `CompleteJournalQuests` | client | Admin | true | Always | 2 |
| `Connect` | both | Player | false | Always | 2 |
| `ConnectLan` | both | Player | false | Always | 2 |
| `Console.Alias` | both | Player | false | Always | 2 |
| `Console.Bind` | both | Player | false | Always | 2 |
| `Console.Clear` | both | Player | false | Always | 0 |
| `Console.ClearTempBindings` | both | Player | false | Always | 0 |
| `Console.MultiCommand` | both | Player | false | Always | 1 |
| `Console.ProfileInfo` | both | Player | false | Always | 0 |
| `Console.RemoveAlias` | both | Player | false | Always | 1 |
| `Console.TempBind` | both | Player | false | Always | 2 |
| `Console.Unbind` | both | Player | false | Always | 1 |
| `ConsumeBlood` | client | Admin | true | Always | 6 |
| `ContactShadows` | client | Player | false | Always | 1 |
| `Copy` | both | Player | false | IfNotLive | 1 |
| `CopyDebugDump` | client | Player | false | IfNotLive | 0 |
| `CopyPositionDump` | client | Player | false | IfNotLive | 0 |
| `CreateAndEquipJewel` | unknown | Admin | false | Always | 10 |
| `CreateAndFullyEquipJewels` | unknown | Admin | false | Always | 1 |
| `CreateDebugDump` | client | Player | false | IfNotLive | 0 |
| `CreateJewel` | unknown | Admin | false | Always | 10 |
| `CreateLegendaryWeapon` | unknown | Admin | false | Always | 8 |
| `CreatePerformanceDump` | client | Player | false | IfNotLive | 0 |
| `DebugViewEnabled` | client | Admin | true | Always | 1 |
| `DecayUserCastles` | client | Admin | true | Always | 1 |
| `DepthOfField` | client | Player | false | Always | 1 |
| `Disconnect` | client | Player | false | Always | 0 |
| `Duel_Instantiate` | client | Admin | true | Always | 2 |
| `DumpAnimationCollections` | both | Player | false | IfNotLive | 0 |
| `DumpArchetypeInformation` | both | Player | false | IfNotLive | 3 |
| `DumpAssetStreamingState` | both | Player | false | IfNotLive | 0 |
| `DumpBlobAssetMemoryInfo` | both | Player | false | IfNotLive | 1 |
| `DumpCameraValues` | client | Player | false | IfNotLive | 0 |
| `DumpChunkFragmentation` | both | Player | false | IfNotLive | 2 |
| `DumpComponentMemoryInfo` | both | Player | false | IfNotLive | 1 |
| `DumpDynamicBufferMemoryInfo` | both | Player | false | IfNotLive | 1 |
| `DumpEntity` | both | Player | false | IfNotLive | 3 |
| `DumpEntityPrefabGUIDInformation` | both | Player | false | IfNotLive | 1 |
| `DumpEntityQueries` | both | Player | false | IfNotLive | 1 |
| `DumpEntityQueryArchetypeMatches` | both | Player | false | IfNotLive | 1 |
| `DumpEverything` | both | Player | false | IfNotLive | 1 |
| `DumpNativeMemorySummary` | both | Player | false | IfNotLive | 1 |
| `DumpPrefabGUIDEntities` | both | Player | false | IfNotLive | 4 |
| `DumpQueryArchetypes` | both | Player | false | IfNotLive | 2 |
| `DumpRuntimeContentManagerState` | both | Player | false | IfNotLive | 0 |
| `DumpSystemMemory` | both | Player | false | IfNotLive | 2 |
| `EnableConsoleDebugView` | client | Admin | true | Always | 1 |
| `EnableOcclusionCulling` | client | Player | false | IfNotLive | 1 |
| `EnableOcclusionCullingDebug` | client | Player | false | IfNotLive | 1 |
| `EnableServerFeature` | client | Admin | true | IfNotLive | 4 |
| `ForceCraftingStations` | client | Admin | true | IfNotLive | 1 |
| `ForceJoinClan` | client | Admin | true | Always | 2 |
| `ForceLoadAnimations` | client | Player | false | IfNotLive | 2 |
| `GarbageCollectArchetypes` | both | Player | false | IfNotLive | 1 |
| `GatherAllAllies` | unknown | Admin | false | Always | 0 |
| `GatherAllAlliesExceptMe` | unknown | Admin | false | Always | 0 |
| `GatherAllNonAllies` | unknown | Admin | false | Always | 0 |
| `GatherAllPlayers` | unknown | Admin | false | Always | 0 |
| `GatherAllPlayersExceptMe` | unknown | Admin | false | Always | 0 |
| `GcCollect` | both | Player | false | IfNotLive | 0 |
| `GenerateBloodPotion` | unknown | Admin | false | Always | 5 |
| `GenerateCastle` | client | Admin | true | IfNotLive | 1 |
| `GenerateCastlesInRegion` | client | Admin | true | IfNotLive | 1 |
| `GenerateJewel` | unknown | Admin | false | Always | 3 |
| `GenerateJewelAtUnitLevel` | unknown | Admin | false | Always | 2 |
| `GenerateJewelVariants` | unknown | Admin | false | Always | 3 |
| `GenerateLegendaryWeapon` | unknown | Admin | false | Always | 2 |
| `give` | unknown | Admin | false | Always | 2 |
| `givecombatpresetandallunlocks` | unknown | Admin | false | Always | 1 |
| `giveset` | unknown | Admin | false | Always | 1 |
| `HideCursor` | client | Player | false | Always | 1 |
| `HideHud` | client | Player | false | Always | 0 |
| `Interpolation_Duration` | client | Player | false | Always | 1 |
| `Interpolation_ExtrapolateOnFail` | client | Player | false | Always | 1 |
| `InventoryRouteDebug` | both | Player | false | IfNotLive | 2 |
| `JobCompilerEnabled` | both | Player | false | IfNotLive | 1 |
| `JobThreads` | both | Player | false | Always | 1 |
| `Kick` | client | Admin | true | Always | 1 |
| `Kill` | client | Player | false | Always | 0 |
| `LimitFps` | both | Player | false | Always | 2 |
| `List` | both | Player | false | Always | 1 |
| `ListIncludingHidden` | both | Player | false | IfNotLive | 1 |
| `ListUsers` | client | Admin | true | Always | 1 |
| `Localization` | unknown | Player | false | Always | 1 |
| `LogDestroyEvents` | both | Player | false | IfNotLive | 2 |
| `LogSceneLoadDurations` | both | Player | false | IfNotLive | 1 |
| `LogVFXInstanceDebugData` | client | Player | false | IfNotLive | 0 |
| `MaxQueuedFrames` | both | Player | false | IfNotLive | 1 |
| `MeasureSystemPerformance` | both | Player | false | IfNotLive | 1 |
| `MotionBlur` | client | Player | false | Always | 1 |
| `NativeLeakDetection` | both | Player | false | Always | 1 |
| `OpenCrashDumpFolder` | both | Player | false | Always | 0 |
| `OpenLogsFolder` | both | Player | false | Always | 0 |
| `PerformChunkDefragmentation` | both | Player | false | IfNotLive | 1 |
| `PlayerInfo` | client | Admin | true | Always | 1 |
| `PlayerPrefs.DeleteAll` | both | Player | false | IfNotLive | 0 |
| `PlayerPrefs.DeleteKey` | both | Player | false | IfNotLive | 1 |
| `PlayerPrefs.Float` | both | Player | false | IfNotLive | 2 |
| `PlayerPrefs.Int` | both | Player | false | IfNotLive | 2 |
| `PlayerPrefs.String` | both | Player | false | IfNotLive | 2 |
| `PlayerTeleport` | unknown | Admin | false | Always | 0 |
| `PreWarmShaders` | both | Player | false | Always | 1 |
| `PrintActionRecords` | unknown | Admin | false | Always | 0 |
| `PrintActiveSequences` | client | Player | false | IfNotLive | 0 |
| `PrintActiveSounds` | client | Player | false | IfNotLive | 0 |
| `PrintAggroOnServer` | client | Player | false | IfNotLive | 1 |
| `PrintAllSequences` | client | Player | false | IfNotLive | 0 |
| `PrintDestroyEvents` | both | Player | false | IfNotLive | 1 |
| `PrintDynamicResSettings` | client | Player | false | IfNotLive | 0 |
| `PrintGlowingVampireInfo` | client | Player | false | IfNotLive | 0 |
| `PrintModificationIdCounters` | both | Player | false | IfNotLive | 0 |
| `PrintSoundDrivers` | client | Player | false | IfNotLive | 0 |
| `PrintSunVfxState` | client | Player | false | IfNotLive | 0 |
| `Reconnect` | both | Player | false | Always | 0 |
| `ReloadInputActions` | client | Player | false | IfNotLive | 0 |
| `RenamePlayer` | client | Admin | true | Always | 2 |
| `SaveCastleBlueprint` | client | Player | false | IfNotLive | 1 |
| `ServerTime` | client | Admin | true | Always | 1 |
| `SetAdminLevel` | client | Admin | true | IfNotLive | 2 |
| `SetAlternatingServerUpdate` | both | Player | false | IfNotLive | 1 |
| `SetArchetypeCleanupSettings` | both | Player | false | IfNotLive | 5 |
| `SetControllerInputScheme` | both | Player | false | IfNotLive | 1 |
| `SetDisableSystemDisabled` | both | Player | false | IfNotLive | 2 |
| `SetDynamicResFraction` | client | Player | false | Always | 1 |
| `SetMaximumLoadedClientChunks` | both | Player | false | Never | 1 |
| `SetPlayerMuted` | client | Admin | true | Always | 3 |
| `SetPlayerMutedById` | client | Admin | true | Always | 3 |
| `SetPropertyBlocksEnabled` | client | Player | false | IfNotLive | 1 |
| `SetQualityAssuranceDebuggingEnabled` | both | Player | false | Always | 1 |
| `SetResolution` | both | Player | false | Always | 2 |
| `SetTextFontScaling` | both | Player | false | Always | 1 |
| `SetVideoPlayMode` | both | Player | false | IfNotLive | 1 |
| `ShowActionRecords` | unknown | Admin | false | Always | 1 |
| `ShowBitMasks` | both | Player | false | IfNotLive | 1 |
| `ShowHud` | client | Player | false | Always | 0 |
| `ShowLineOfSight` | both | Player | false | IfNotLive | 1 |
| `ShowLineOfSightTiles` | both | Player | false | Always | 1 |
| `ShowProjectedSunblockers` | both | Player | false | Always | 1 |
| `ShowTileCollision` | both | Player | false | Always | 1 |
| `ShowVisualLineOfSight` | both | Player | false | IfNotLive | 1 |
| `SpawnLightningLight` | client | Player | false | IfNotLive | 5 |
| `SpawnSequenceTargetAOE` | client | Player | false | IfNotLive | 2 |
| `StartDeltaTimeTracker` | client | Player | false | Always | 0 |
| `StartTryReproGlowingVampire` | both | Player | false | IfNotLive | 3 |
| `Steam.SetSteamFloatingKeyboardRectSettings` | unknown | Player | false | IfNotLive | 2 |
| `Steam.ShowFloatingGamepadTextInput` | unknown | Player | false | IfNotLive | 5 |
| `StopDeltaTimeTracker` | client | Player | false | Always | 0 |
| `Teleport` | unknown | Admin | false | Always | 5 |
| `TeleportPlayerToMe` | unknown | Admin | false | Always | 1 |
| `TeleportPlayerToMousePosition` | unknown | Admin | false | Always | 1 |
| `TeleportToChunk` | unknown | Admin | false | Always | 1 |
| `TeleportToChunkWaypoint` | unknown | Admin | false | Always | 1 |
| `TeleportToMapMarker` | unknown | Admin | false | Always | 0 |
| `TeleportToNearestUnitOfType` | unknown | Admin | false | Always | 1 |
| `TeleportToNether` | unknown | Admin | false | Always | 0 |
| `TeleportToPlayer` | unknown | Admin | false | Always | 1 |
| `ToggleDebugViewCategory` | client | Admin | true | Always | 1 |
| `ToggleInvulnerable` | client | Admin | true | Always | 1 |
| `ToggleObserve` | client | Admin | true | Always | 1 |
| `ToggleSetting` | both | Player | false | Always | 2 |
| `TriggerAutoSaveOnServer` | client | Admin | true | Always | 0 |
| `TryFixCrash` | both | Player | false | IfNotLive | 1 |
| `UnBan` | client | Admin | true | Always | 1 |
| `UnloadUnusedAssets` | both | Player | false | Always | 0 |
| `UseHybridStreaming` | client | Player | false | IfNotLive | 2 |
| `UseOptimizedQueries` | both | Player | false | IfNotLive | 2 |
| `UseSystemOverheadOptimization` | both | Player | false | IfNotLive | 1 |
| `WarEvent_CloseGate` | client | Admin | true | Always | 1 |
| `WarEvent_ClosePortal` | client | Admin | true | Always | 2 |
| `WarEvent_Schedule` | client | Admin | true | Always | 2 |
| `WarEvent_SetRemainingTime` | client | Admin | true | Always | 1 |
| `WarEvent_Start` | client | Admin | true | Always | 1 |
| `WarEvent_StartInChunk` | client | Admin | true | Always | 3 |

## Conditional voice and optional extensions

- [Vivox guide](https://github.com/AudaciousBovine/VRising-Modding-Wiki/blob/ef365f233d2515e9d5d0b7c7a469988a1aaf3465/user/voice-chat.md): ServerVoipSettings.json fields VOIPEnabled, VOIPIssuer, VOIPSecret, VOIPVivoxDomain, VOIPAPIEndpoint, VOIPAppUserId, VOIPAppUserPwd, VOIPConversationalDistance, VOIPAudibleDistance, VOIPFadeIntensity. 10 names, external account/service, sensitive keys, client opt-in and proximity limitations. [PS5 FAQ](https://guides.playvrising.com/hc/en-us/articles/19358768645533-PlayStation-5-FAQ) as of Dec 2025 says proximity unavailable; verify current PS5 separately.
- [Diyagi wrapper 4f6e899217b50947774b69a776cb48537fa02480](https://github.com/Diyagi/vrising-server-docker/tree/4f6e899217b50947774b69a776cb48537fa02480): Ubuntu 24.04 + WineHQ 9. Its README has 92 environment rows across four tables (16 wrapper, 28 game-provided VR_ aliases, 45 wrapper host-generation, 3 gameplay generation), plus repeats of ten stock RCON commands. Names below, not extra native settings:
  - Container Environment Variables (16): `PUID`, `PGID`, `TZ`, `UPDATE_ON_BOOT`, `COMPILE_HOST_SETTINGS`, `COMPILE_GAME_SETTINGS`, `AUTO_UPDATE_ENABLED`, `AUTO_UPDATE_CRON_EXPRESSION`, `AUTO_UPDATE_WARN_MINUTES`, `AUTO_UPDATE_WARN_MESSAGE`, `AUTO_REBOOT_ENABLED`, `AUTO_REBOOT_CRON_EXPRESSION`, `AUTO_REBOOT_WARN_MINUTES`, `AUTO_REBOOT_WARN_MESSAGE`, `AUTO_ANNOUNCE_ENABLED`, `AUTO_ANNOUNCE_CRON_EXPRESSION`.
  - Host Settings Environment Variables (Game Server) (28): `VR_NAME`, `VR_DESCRIPTION`, `VR_GAME_PORT`, `VR_QUERY_PORT`, `VR_ADDRESS`, `VR_HIDEIPADDRESS`, `VR_MAX_USERS`, `VR_MAX_ADMINS`, `VR_FPS`, `VR_LOWER_FPS_WHEN_EMPTY`, `VR_LOWER_FPS_WHEN_EMPTY_VALUE`, `VR_PASSWORD`, `VR_SECURE`, `VR_LIST_ON_EOS`, `VR_LIST_ON_STEAM`, `VR_PRESET`, `VR_DIFFICULTY_PRESET`, `VR_SAVE_NAME`, `VR_SAVE_COUNT`, `VR_SAVE_INTERVAL`, `VR_AUTOSAVESMARTKEEP`, `VR_LAN_MODE`, `VR_RESET_DAYS_INTERVAL`, `VR_DAY_OF_RESET`, `VR_RCON_ENABLED`, `VR_RCON_PORT`, `VR_RCON_PASSWORD`, `VR_RCON_BIND_ADDRESS`.
  - Host Settings Environment Variables  (45): `FALLBACK_PORT`, `MIN_FREE_SLOTS_FOR_NEW_USERS`, `AI_UPDATES_PER_FRAME`, `SERVER_BRANCH`, `COMPRESS_SAVE_FILES`, `RUN_PERSISTENCE_TESTS_ON_SAVE`, `DUMP_PERSISTENCE_SUMMARY_ON_SAVE`, `STORE_PERSISTENCE_DEBUG_DATA`, `GIVE_STARTER_ITEMS`, `LOG_ALL_NETWORK_EVENTS`, `LOG_ADMIN_EVENTS`, `LOG_DEBUG_EVENTS`, `ADMIN_ONLY_DEBUG_EVENTS`, `EVERYONE_IS_ADMIN`, `DISABLE_DEBUG_EVENTS`, `ENABLE_DANGEROUS_DEBUG_EVENTS`, `TRACK_ARCHETYPE_CREATIONS_ON_STARTUP`, `SERVER_START_TIME_OFFSET`, `PERSISTENCE_VERSION_OVERRIDE`, `USE_TELEPORT_PLAYERS_OUT_OF_COLLISION_FIX`, `REMOTE_BANS_URL`, `REMOTE_ADMINS_URL`, `AFK_KICK_TYPE`, `AFK_KICK_DURATION`, `AFK_KICK_WARNING_DURATION`, `AFK_KICK_PLAYER_RATIO`, `ENABLE_BACKTRACE_ANR`, `ANALYTICS_ENABLED`, `ANALYTICS_ENVIRONMENT`, `ANALYTICS_DEBUG`, `USE_DOUBLE_TRANSPORT_LAYER`, `PRIVATE_GAME`, `API_ENABLED`, `API_ADDRESS`, `API_PORT`, `API_BASE_PATH`, `API_ACCESS_LIST`, `API_PROMETHEUS_DELAY`, `RCON_TIMEOUT_SECONDS`, `RCON_MAX_PASSWORD_TRIES`, `RCON_BAN_MINUTES`, `RCON_SEND_AUTH_IMMEDIATELY`, `RCON_MAX_CONNECTIONS_PER_IP`, `RCON_MAX_CONNECTIONS`, `RCON_EXPERIMENTAL_COMMANDS_ENABLED`.
  - Game Settings Environment Variables (3): `GAME_DIFFICULTY`, `GAMEMODE_TYPE`, `CLAN_SIZE`.
  - Inspected scripts/start.sh, update.sh, compile-hostsettings.sh and shutdown_gameserver.sh. Update-on-boot true by wrapper example, optional scheduled update/reboot/announce, JSON generation if enabled; startup script checks AVX. Stop via Wine taskkill and wait, not proof of completed save; RCON minimum wait claimed by wrapper. Auto-update script tests RCON and uses a warning list; observed inconsistent variable used for warning regex (AUTO_REBOOT_WARN_MINUTES in update.sh), requiring validation; do not adopt as-is.
- [TrueOsiris wrapper cce267ba7c83eab33b0485cea063d22edfad7ee5](https://github.com/TrueOsiris/docker-vrising/tree/cce267ba7c83eab33b0485cea063d22edfad7ee5): Ubuntu/Wine compatibility, persistent data and binary volume separated, branch selection, SteamCMD Windows platform forced. start.sh updates/validates on each start, manipulates logs, uses SIGTERM and wineserver cleanup, performs permissive Steam cache chmod and has a fallback renaming a binary plugin when AVX missing. These are risky/unverified actions, not approved procedures; do not alter game binaries or weaken permissions to claim support. Reported passworded Steam join limitation; verify current EOS/direct join.
- [BepInEx install reference](https://github.com/AudaciousBovine/VRising-Modding-Wiki/blob/ef365f233d2515e9d5d0b7c7a469988a1aaf3465/user/bepinex_install.md): loaders, IL2CPP interop, native DLL injection, config/log/patchers/plugins and client/server scope; use verified version-specific artifacts from authorized source. Steam updates may overwrite or break dependencies. No verified console mod compatibility.
- [VampireCommandFramework 49faa2ed38b7c35e0a05ce0a7f973261c7d58620](https://github.com/decaprime/VampireCommandFramework/tree/49faa2ed38b7c35e0a05ce0a7f973261c7d58620): command framework, typed parameters, admin permissions, help, config dump/set, plugin version listing, chat commands (dot prefixes); plugin scopes and secret-sensitive output independently governed.
- [KindredCommands d956d65a3f05322c4430130b272d2d64cc906265](https://github.com/Odjit/KindredCommands/tree/d956d65a3f05322c4430130b272d2d64cc906265): verified plugin source guards VRisingServer product; loads config, patches Harmony and registers VCF commands; Database.cs persists staff.json, nospawn.json, canwipe.txt, autoadmin.txt in BepInEx config. README's 141 backtick-starting command documentation bullets (not guaranteed unique or executable, including nested syntax); grouped staff/role assignment, clan/castle, spawn restrictions, announcements, gear, servants/prisoners, player info and player commands. Commands potentially destructive/unbinding player IDs, handing over castle ownership, changing progression or persistent auto-admin; do not treat these as stock, authorize separately, protect private data and preserve extra plugin state. Unverified compatibility with latest build. Count only documentary rows; no plugin execution.
- Other community extension leads (e.g. Bloodcraft progression) are optional separate investigations; no source or release certification implied. Native mods unsupported by publisher to extent not documented, license/entitlement review before packaging.

## Verification boundary

Separate evidence dimensions: 30 current PC publisher host fields / 28 PS5, 88 community host rows, 162 structured gameplay rows plus 5 template-only leads, 196 console records, 10 publisher RCON commands, 10 VoIP keys, 92 wrapper env rows, 141 KindredCommands documentation bullet leads. 64 boss, 30 quest and 3 research ID references not counted as new setting fields; no game content included. All are documentary evidence, not extra capability groups or approved controls. Required later: inspect installed source/runtime schema and defaults, precedence, saved-state effects, invalid/unknown fields, actual API route and authorization, RCON help/experimental guards, platform-specific identity and permissions, graceful shutdown under native OS/Wine, fresh and legacy save/recovery isolated tests, real workload and mod compatibility.
