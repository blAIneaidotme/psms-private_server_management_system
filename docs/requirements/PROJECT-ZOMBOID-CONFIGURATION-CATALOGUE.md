# Project Zomboid — versioned configuration and operational evidence

**Date:** 2026-12-17  
**Status:** Documentary catalogue accompanying [independent capability inventory](PROJECT-ZOMBOID-CAPABILITY-INVENTORY.md). No game package, proprietary source, assets or mod contents acquired; no executable compatibility, parser conformance, live server or restore certified. Evidence counts are not capability-group counts.

## Evidence scope and precedence

- Current publisher [42.23 release](https://projectzomboid.com/blog/news/2026/12/build-42-23-released/) and [legacy retirement](https://projectzomboid.com/blog/news/2026/12/update-on-build-41-and-back-up-betas/), Dec 14 and Dec 8; [server app metadata](https://steamdb.info/app/380870/depots/) public build 27379959, pre-release 27293642. The release announcement supersedes the initial warning: public client legacy41, 42.19.2 and 42.21 branches removed, no 42.22 backup; temporary restricted legacy41backup client only, dedicated app availability unknown. No 41-to-42 save migration. Distinct build IDs even when the version label agrees.
- [Current 42.23 server settings extraction](https://pindrop.gg/project-zomboid/dedicated-server) claims shipped data from December 14 depot; secondary, not independently acquired. [Publisher Java API](https://projectzomboid.com/modding/zombie/network/ServerOptions.html) and [B41 archive](https://projectzomboid.com/modding41/zombie/network/ServerOptions.html) corroborate structural distinctions but are not release-pinned runtime schemas: Java fields are not the exact serialized INI names.
- [Current sandbox reference](https://pindrop.gg/project-zomboid/sandbox-settings) reports 269 settings; [pinned October 25 survey](https://github.com/Zackpaul15/Project-Zomboid-Systems/blob/97b00df12ae718bef7af279c4119ba864f62d1d5/modding/data/sandbox-options.csv) also contains 269 records. Exact field-level present-release equivalence not established. [Current API](https://projectzomboid.com/modding/zombie/SandboxOptions.html) vs [B41 archive](https://projectzomboid.com/modding41/zombie/SandboxOptions.html) corroborate type/name changes. Raw API names and presets may differ from serialized names and generated effective values.
- [September command-registry survey, build 24909836](https://wiki.supercraft.host/wiki/project-zomboid/console_commands/) 78 command entries, 92 total names with aliases; not 42.23 binary inspection. [Roles](https://projectzom.com/admin-guide.html), [42.21 role issue](https://pzfans.com/admin_panel_mia_quick_fixes_for_zomboid_b4142_powers/), [RCON](https://vainasher.github.io/project-zomboid-kb/admins/admins-rcon-commands/) and [backup layout](https://vainasher.github.io/project-zomboid-kb/admins/admins-backups-migration/) secondary.
- [Optional community container pinned 5f9d6fc2](https://github.com/SixFourSeven-2077/pzserver-docker/tree/5f9d6fc2a6abc5f437cf321da02eec521b26a193), August 7; fetched templates, .env.example, Dockerfile, Compose, entrypoint and four helper scripts directly. Observed 422 unique explicit env assignments, 144 distinct INI substitutions and 270 distinct sandbox substitutions (269 options + VERSION). August source is not proof of December functionality; not adopted. No official image identified.
- Expose only factual identifiers and numeric/default/range observations for research; no proprietary game files or source distributed. Redact secret values and privately retained user configuration. [Publisher mod policy](https://projectzomboid.com/blog/modding-policy/) and [terms](https://projectzomboid.com/blog/support/terms-conditions/) require future packaging/permission review.

## Dedicated startup, generated files and precedence

App 380870 anonymously acquired through SteamCMD; client app 108600 is separate. Default game ports UDP 16261 and 16262; conditional Source RCON TCP 27015. Windows StartServer64.bat, StartServer64_nosteam.bat; Linux start-server.sh; Mac StartServer.command reported but not executable-verified. Windows shipped heap flags -Xms16g -Xmx16g and Linux -Xmx8g in ProjectZomboid64.json are **not** measured RAM requirements. Do not equate heap with total process or host footprint. First run may block for administrator password; distinguish bootstrapping from later launch. Profile identity -servername; root -cachedir= or service user's Zomboid directory. Five file names in server code: Server/<name>.ini, <name>_SandboxVars.lua, <name>_spawnpoints.lua, <name>_spawnregions.lua, <name>_zombies.ini (generation/status of last file uncertain). Save world path and DB use same name. Native INI, sandbox Lua tables, existing map_sand.bin and spawn scripts differ in ownership and timing. Never execute untrusted Lua to parse it. Server config may be live-reloaded, but hot-reloadability and persistence require per-key proof; newly generated world rules do not necessarily modify already generated chunks.

### 21 observed startup flags

| Argument | Evidence / boundary |
| --- | --- |
| -adminpassword | Bootstrap secret; avoid argv disclosure; actual update behavior unverified |
| -adminusername | Bootstrap administrator identity |
| -cachedir= | Per-instance data root; verify path and permissions |
| -nosteam | Distinct non-Steam network mode; client must match |
| -servername | Internal name, not public display name; default servertest |
| -anti-cheats | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -console_dot_txt_size_kb= | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -coop | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -debugLogFile= | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -debuglog= | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -disablelog= | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -gui | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -ip | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -no-attachment | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -no-foraging | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -no-worldgen | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -port | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -seed= | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -steamvac | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -udpport | Observed token only; syntax/semantics and compatibility must be verified before exposing |
| -useTimeStampedLogFileNames= | Observed token only; syntax/semantics and compatibility must be verified before exposing |

Additional older -statistic lead not in this extraction; not counted or approved. Don't expose debugging/security-disabling switches as default features.

## Native INI: 145 current field leads

Every name from December 14 secondary extraction; displayed default or default followed by implementation range, not a guarantee of valid operating values. 23 had no source tooltip; 2 defaults truncated, one masked. Port ranges include 0 but do not establish a usable network endpoint. Empty means empty string; run-time value means generated value. Strings may contain special characters, avoid generic split/rewrite; preserve exact case/unknown fields. Rows with secrets intentionally do not encode private values. No generated configuration file is being redistributed.

| Key | Reported default / bounds | Tooltip status |
| --- | --- | --- |
| `PVP` | true | present |
| `PVPLogToolChat` | true | present |
| `PVPLogToolFile` | true | present |
| `PauseEmpty` | true | present |
| `GlobalChat` | true | present |
| `ChatStreams` | s,r,a,w,y,sh,f,all | absent |
| `Open` | true | present |
| `ServerWelcomeMessage` | string; source truncated | present |
| `DisplayUserName` | true | present |
| `ShowFirstAndLastName` | false | present |
| `UsernameDisguises` | false | absent |
| `HideDisguisedUserName` | false | absent |
| `SwitchZombiesOwnershipEachUpdate` | false | absent |
| `SpawnPoint` | 0,0,0 | present |
| `SafetySystem` | true | present |
| `ShowSafety` | true | present |
| `SafetyToggleTimer` | 2 0–1000 | present |
| `SafetyCooldownTimer` | 3 0–1000 | present |
| `SafetyDisconnectDelay` | 60 0–60 | absent |
| `SpawnItems` | (empty) | present |
| `DefaultPort` | 16261 0–65535 | present |
| `UDPPort` | 16262 0–65535 | absent |
| `ResetID` | 1000000000 0–2147483647 | present |
| `Mods` | (empty) | present |
| `Map` | Muldraugh, KY | present |
| `DoLuaChecksum` | true | present |
| `DenyLoginOnOverloadedServer` | true | absent |
| `Public` | false | present |
| `PublicName` | My PZ Server | present |
| `PublicDescription` | (empty) | present |
| `MaxPlayers` | 32 1–254 | present |
| `PingLimit` | 0 0–2147483647 | present |
| `SafehousePreventsLootRespawn` | true | present |
| `DropOffWhiteListAfterDeath` | false | present |
| `NoFire` | false | present |
| `AnnounceDeath` | false | present |
| `AnnounceAnimalDeath` | false | present |
| `SaveWorldEveryMinutes` | 0 0–2147483647 | present |
| `PlayerSafehouse` | false | present |
| `AdminSafehouse` | false | present |
| `SafehouseAllowTrepass` | true | present |
| `SafehouseAllowFire` | true | present |
| `SafehouseAllowLoot` | true | present |
| `SafehouseAllowRespawn` | false | present |
| `SafehouseDaySurvivedToClaim` | 0 0–2147483647 | present |
| `SafeHouseRemovalTime` | 144 0–2147483647 | present |
| `SafehouseAllowNonResidential` | false | present |
| `SafehouseDisableDisguises` | true | absent |
| `MaxSafezoneSize` | 20000 0–2147483647 | absent |
| `AllowDestructionBySledgehammer` | true | present |
| `SledgehammerOnlyInSafehouse` | false | present |
| `War` | false | absent |
| `WarStartDelay` | 600 60–2147483647 | present |
| `WarDuration` | 3600 60–2147483647 | present |
| `WarSafehouseHitPoints` | 3 0–2147483647 | present |
| `ServerPlayerID` | 2147483647 | present |
| `RCONPort` | 27015 0–65535 | present |
| `RCONPassword` | (empty) | present |
| `DiscordEnable` | false | present |
| `DiscordToken` | (empty) | present |
| `DiscordChatChannel` | (empty) | present |
| `DiscordLogChannel` | (empty) | present |
| `DiscordCommandChannel` | (empty) | present |
| `WebhookAddress` | (empty) | present |
| `Password` | (empty) | present |
| `MaxAccountsPerUser` | 0 0–2147483647 | present |
| `AllowCoop` | true | present |
| `SleepAllowed` | false | present |
| `SleepNeeded` | false | present |
| `KnockedDownAllowed` | false | present |
| `SneakModeHideFromOtherPlayers` | true | absent |
| `UltraSpeedDoesnotAffectToAnimals` | false | absent |
| `WorkshopItems` | (empty) | present |
| `SteamScoreboard` | false | present |
| `SteamVAC` | true | present |
| `UPnP` | true | present |
| `VoiceEnable` | true | present |
| `VoiceMinDistance` | 10 0–100000 | present |
| `VoiceMaxDistance` | 100 0–100000 | present |
| `Voice3D` | true | present |
| `SpeedLimit` | 70 10–150 | absent |
| `LoginQueueEnabled` | false | absent |
| `LoginQueueConnectTimeout` | 60 20–1200 | absent |
| `server_browser_announced_ip` | (empty) | present |
| `PlayerRespawnWithSelf` | false | present |
| `PlayerRespawnWithOther` | false | present |
| `FastForwardMultiplier` | 40 1–100 | present |
| `DisableSafehouseWhenOwnerConnected` | false | present |
| `Faction` | true | present |
| `FactionDaySurvivedToCreate` | 0 0–2147483647 | present |
| `FactionPlayersRequiredForTag` | 1 1–2147483647 | present |
| `DisableRadioStaff` | false | present |
| `DisableRadioAdmin` | true | present |
| `DisableRadioGM` | true | present |
| `DisableRadioOverseer` | false | present |
| `DisableRadioModerator` | false | present |
| `DisableRadioInvisible` | true | present |
| `ClientCommandFilter` | filter string; source truncated | present |
| `ClientActionLogs` | ISEnterVehicle;ISExitVehicle;ISTakeEngineParts; | present |
| `PerkLogs` | true | present |
| `ItemNumbersLimitPerContainer` | 0 0–9000 | present |
| `BloodSplatLifespanDays` | 0 0–365 | present |
| `AllowNonAsciiUsername` | false | present |
| `BanKickGlobalSound` | true | absent |
| `RemovePlayerCorpsesOnCorpseRemoval` | false | present |
| `TrashDeleteAll` | false | present |
| `PVPMeleeWhileHitReaction` | false | present |
| `MouseOverToSeeDisplayName` | true | present |
| `HidePlayersBehindYou` | true | present |
| `PVPMeleeDamageModifier` | 30 0–500 | present |
| `PVPFirearmDamageModifier` | 50 0–500 | present |
| `CarEngineAttractionModifier` | 0.5 0–10 | present |
| `PlayerBumpPlayer` | false | present |
| `MapRemotePlayerVisibility` | 1 1–4 | present |
| `BackupsCount` | 5 1–300 | absent |
| `BackupsOnStart` | true | absent |
| `BackupsOnVersionChange` | true | absent |
| `BackupsPeriod` | 0 0–1500 | absent |
| `DisableVehicleTowing` | false | present |
| `DisableTrailerTowing` | false | present |
| `DisableBurntTowing` | false | present |
| `BadWordListFile` | (empty) | present |
| `GoodWordListFile` | (empty) | present |
| `BadWordPolicy` | 3 1–3 | present |
| `BadWordReplacement` | [HIDDEN] | present |
| `AntiCheatSafety` | 2 1–4 | present |
| `AntiCheatSpeed` | 2 1–4 | present |
| `AntiCheatNoClip` | 4 1–4 | present |
| `AntiCheatHit` | 2 1–4 | present |
| `AntiCheatPacketException` | 4 1–4 | present |
| `AntiCheatPacketRate` | 3 1–4 | present |
| `AntiCheatPermission` | 2 1–4 | present |
| `AntiCheatXP` | 2 1–4 | present |
| `AntiCheatSafeHouse` | 2 1–4 | present |
| `AntiCheatPlayer` | 2 1–4 | present |
| `AntiCheatChecksum` | 2 1–4 | present |
| `MultiplayerStatisticsPeriod` | 1 0–10 | present |
| `DisableScoreboard` | false | present |
| `HideAdminsInPlayerList` | false | present |
| `MaxPacketsPerSecond` | 300 100–1000 | present |
| `ShowCoordinates` | false | present |
| `Seed` | set at run time | present |
| `UsePhysicsHitReaction` | false | absent |
| `ChatMessageCharacterLimit` | 200 64–1024 | absent |
| `ChatMessageSlowModeTime` | 3 1–30 | absent |

### Interpretation and conflicting evidence

- Public listing is separate from access: Public=false is not a privacy guarantee for Steam servers; Password, Open, whitelist and SteamID bans are independent. Join password, per-user password, administrator password and RCON password are different secrets. UPnP may modify the gateway; require separate authorization. Do not assume outdated per-player TCP or Steam discovery port ranges.
- MaxPlayers default 32 and range 1–254; tooltip cautions about poor streaming/desynchronization above 32. Admins may be excluded from the count. Record resource measurements, not guaranteed scalability. MaxPacketsPerSecond is new in 42.23, distinct from AntiCheatPacketRate and login queue.
- Safety system depends on PVP; sleep needed depends on sleep allowed; sledgehammer restriction depends on destruction being enabled; safehouse, faction, war and cleanup options have cross-field effects. MapRemotePlayerVisibility enum 1–4: hidden, friends, friends/nearby, everyone. Numeric enum values require exact build labels; e.g. BadWordPolicy tooltip describes 4 actions but extracted range is 1–3. No silent clamping or invented fourth action.
- 11 named AntiCheat settings report enum range 1–4; historical B41 has AntiCheatProtectionType1–24 booleans plus ThresholdMultiplier keys including types 2, 3, 4, 9, 15, 20, 22, 24. Don't map these by ordinal; preserve existing security posture and verify modes. Current unpinned Javadoc lists 10 named anti-cheats, while Dec14 sample includes AntiCheatPacketRate. 
- BackupsCount / BackupsOnStart / BackupsOnVersionChange / BackupsPeriod describe native rotation triggers; actual intervals, inclusion, consistency and exact directory to inspect in isolated fixture. SaveWorldEveryMinutes controls loaded-area saving, not full recovery proof; map normally saves on unload. Preserve ResetID and ServerPlayerID (generated identity values; source tooltip has ambiguous mismatch wording). Changing Seed or deleting map_worldgen.bin is an explicitly destructive world-generation operation, not ordinary config edit.
- SpawnPoint is coordinate tuple with 0,0,0 sentinel; SpawnItems comma-separated; WorkshopItems and Mods semicolon-separated, Map folder names may themselves contain comma. Do not normalize separators globally. ClientCommandFilter includes signed wildcard rules; ClientActionLogs is semicolon-separated. Discord and webhook are external egress, credentials, chat and admin-command exposure; require opt-in and permission verification.
- B41 legacy loot respawn settings such as HoursForLootRespawn, MaxItemsForLootRespawn, ConstructionPreventsLootRespawn and SeenHoursPreventLootRespawn appear as B42 sandbox fields, not the current INI list. B41 AutoCreateUserInWhiteList appears in historical API but absent from current 145-field table. B41 XpMultiplier vs B42 MultiplierConfig.Global and per-skill controls; B41 categorical food/etc. loot values vs current numeric LootNew controls. No automatic migration across 41/42. Preserve old source files even where keys are unsupported.

## 269 pinned sandbox options

The survey's 269 distinct exact serialized paths, type, bounds, constructor default, Apocalypse preset and effective default are indexed below. Source is a pinned October file, count independently corroborated by December current secondary list; do not claim all values are still exact. Empty cells indicate no numeric bound or unavailable source value, not zero. Enum numbers are **indices**, not display labels; verify publisher localization/preset and actual generated Lua. Strings are reported by length rather than copying text. Nested table paths are distinct from top-level INI keys. 12 secondary current groups: zombie population (21), zombie lore (29), time (9), utilities/events (18), loot (47), nature/weather/farming (22), health/food (28), skills/XP/reading (43), vehicles/fuel (19), firearms (6), animals/rats (16), map/basement/cleanup (11). Reported presets Apocalypse, Rising, Outbreak, Extinction, Six Months Later; availability on dedicated profile and exact build values require direct test. Constructor vs effective default can differ (e.g. ZombieRespawn 2 vs 4), so neither substitute for actual selected preset. Version header is metadata.

| Serialized path | Type | Min | Max | Java default | Apocalypse | Effective | Settings-page lead |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `Zombies` | enum | 1 | 6 | 4 | 4 | 4 | Zombie |
| `Distribution` | enum | 1 | 2 | 1 | 1 | 1 | Zombie |
| `ZombieVoronoiNoise` | boolean |  |  | true | true | true | Zombie |
| `ZombieRespawn` | enum | 1 | 4 | 2 | 4 | 4 | Zombie |
| `ZombieMigrate` | boolean |  |  | true | true | true | Zombie |
| `DayLength` | enum | 1 | 27 | 4 | 4 | 4 | TimeOptions |
| `StartYear` | enum | 1 | 100 | 1 | 1 | 1 |  |
| `StartMonth` | enum | 1 | 12 | 7 | 7 | 7 | TimeOptions |
| `StartDay` | enum | 1 | 31 | 23 | 9 | 9 | TimeOptions |
| `StartTime` | enum | 1 | 9 | 2 | 2 | 2 | TimeOptions |
| `DayNightCycle` | enum | 1 | 3 | 1 | 1 | 1 | Meta |
| `ClimateCycle` | enum | 1 | 6 | 1 | 1 | 1 | Meta |
| `FogCycle` | enum | 1 | 3 | 1 | 1 | 1 | Meta |
| `WaterShut` | enum | 1 | 9 | 2 | 2 | 2 | WorldOptions |
| `ElecShut` | enum | 1 | 9 | 2 | 2 | 2 | WorldOptions |
| `AlarmDecay` | enum | 1 | 6 | 2 | 2 | 2 | WorldOptions |
| `WaterShutModifier` | integer | -1 | 2147483647 | 14 | 14 | 14 | WorldOptions |
| `ElecShutModifier` | integer | -1 | 2147483647 | 14 | 14 | 14 | WorldOptions |
| `AlarmDecayModifier` | integer | -1 | 2147483647 | 14 | 14 | 14 |  |
| `FoodLootNew` | double | 0 | 4 | 0.6 | 0.8 | 0.8 | Loot |
| `LiteratureLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `SkillBookLoot` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `RecipeResourceLoot` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `MedicalLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `SurvivalGearsLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `CannedFoodLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `WeaponLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `RangedWeaponLootNew` | double | 0 | 4 | 0.6 | 1.2 | 1.2 | Loot |
| `AmmoLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `MechanicsLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `OtherLootNew` | double | 0 | 4 | 0.6 | 0.8 | 0.8 | Loot |
| `ClothingLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `ContainerLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `KeyLootNew` | double | 0 | 4 | 0.6 | 0.4 | 0.4 | Loot |
| `MediaLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `MementoLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `CookwareLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `MaterialLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `FarmingLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `ToolLootNew` | double | 0 | 4 | 0.6 | 0.6 | 0.6 | Loot |
| `RollsMultiplier` | double | 0.1 | 100 | 1 | 1 | 1 | Loot |
| `LootItemRemovalList` | string |  |  |  |  | string length 0> | Loot |
| `RemoveStoryLoot` | boolean |  |  | false | false | false | Loot |
| `RemoveZombieLoot` | boolean |  |  | false | false | false | Loot |
| `ZombiePopLootEffect` | integer | 0 | 20 | 10 | 0 | 0 | Loot |
| `InsaneLootFactor` | double | 0 | 0.2 | 0.05 | 0.05 | 0.05 |  |
| `ExtremeLootFactor` | double | 0.05 | 0.6 | 0.2 | 0.2 | 0.2 |  |
| `RareLootFactor` | double | 0.2 | 1 | 0.6 | 0.6 | 0.6 |  |
| `NormalLootFactor` | double | 0.6 | 2 | 1 | 1 | 1 |  |
| `CommonLootFactor` | double | 1 | 3 | 2 | 2 | 2 |  |
| `AbundantLootFactor` | double | 2 | 4 | 3 | 3 | 3 |  |
| `Temperature` | enum | 1 | 5 | 3 | 3 | 3 | NatureOptions |
| `Rain` | enum | 1 | 5 | 3 | 3 | 3 | NatureOptions |
| `ErosionSpeed` | enum | 1 | 5 | 3 | 4 | 4 | NatureOptions |
| `ErosionDays` | integer | -1 | 36500 | 0 | 0 | 0 | NatureOptions |
| `Farming` | enum | 1 | 5 | 3 | 3 | 3 |  |
| `CompostTime` | enum | 1 | 8 | 2 | 2 | 2 | NatureOptions |
| `StatsDecrease` | enum | 1 | 5 | 3 | 3 | 3 | Character |
| `NatureAbundance` | enum | 1 | 5 | 3 | 3 | 3 | NatureOptions |
| `Alarm` | enum | 1 | 6 | 4 | 4 | 4 | WorldOptions |
| `LockedHouses` | enum | 1 | 6 | 4 | 6 | 6 | WorldOptions |
| `StarterKit` | boolean |  |  | false | false | false | Character |
| `Nutrition` | boolean |  |  | false | true | true | Character |
| `FoodRotSpeed` | enum | 1 | 5 | 3 | 3 | 3 | WorldOptions |
| `FridgeFactor` | enum | 1 | 6 | 3 | 3 | 3 | WorldOptions |
| `SeenHoursPreventLootRespawn` | integer | 0 | 2147483647 | 0 | 0 | 0 | Loot |
| `HoursForLootRespawn` | integer | 0 | 2147483647 | 0 | 0 | 0 | Loot |
| `MaxItemsForLootRespawn` | integer | 0 | 2147483647 | 5 | 5 | 5 | Loot |
| `ConstructionPreventsLootRespawn` | boolean |  |  | true | true | true | Loot |
| `WorldItemRemovalList` | string |  |  |  | string length 114> | string length 114> | WorldOptions |
| `HoursForWorldItemRemoval` | double | 0 | 2147483647 | 24 | 24 | 24 | WorldOptions |
| `ItemRemovalListBlacklistToggle` | boolean |  |  | false | false | false | WorldOptions |
| `TimeSinceApo` | enum | 1 | 13 | 1 | 1 | 1 | TimeOptions |
| `PlantResilience` | enum | 1 | 5 | 3 | 3 | 3 | NatureOptions |
| `PlantAbundance` | enum | 1 | 5 | 3 | 3 | 3 |  |
| `EndRegen` | enum | 1 | 5 | 3 | 3 | 3 | Character |
| `Helicopter` | enum | 1 | 4 | 2 | 2 | 2 | Meta |
| `MetaEvent` | enum | 1 | 3 | 2 | 2 | 2 | Meta |
| `SleepingEvent` | enum | 1 | 3 | 1 | 1 | 1 | Meta |
| `GeneratorFuelConsumption` | double | 0 | 100 | 0.1 | 0.1 | 0.1 | Meta |
| `GeneratorSpawning` | enum | 1 | 7 | 5 | 4 | 4 | Loot |
| `AnnotatedMapChance` | enum | 1 | 6 | 4 | 4 | 4 | Meta |
| `CharacterFreePoints` | integer | -100 | 100 | 0 | 0 | 0 | Character |
| `ConstructionBonusPoints` | enum | 1 | 5 | 3 | 3 | 3 | Character |
| `NightDarkness` | enum | 1 | 4 | 3 | 3 | 3 | NatureOptions |
| `NightLength` | enum | 1 | 5 | 3 | 3 | 3 |  |
| `BoneFracture` | boolean |  |  | true | true | true | Character |
| `InjurySeverity` | enum | 1 | 3 | 2 | 2 | 2 | Character |
| `HoursForCorpseRemoval` | double | -1 | 2147483647 | -1 | 216 | 216 | Meta |
| `DecayingCorpseHealthImpact` | enum | 1 | 5 | 3 | 3 | 3 | Meta |
| `ZombieHealthImpact` | boolean |  |  | false | false | false | Meta |
| `BloodLevel` | enum | 1 | 5 | 3 | 3 | 3 | Meta |
| `ClothingDegradation` | enum | 1 | 4 | 3 | 3 | 3 | Character |
| `FireSpread` | boolean |  |  | true | true | true | WorldOptions |
| `DaysForRottenFoodRemoval` | integer | -1 | 2147483647 | -1 | -1 | -1 | WorldOptions |
| `AllowExteriorGenerator` | boolean |  |  | true | true | true | WorldOptions |
| `MaxFogIntensity` | enum | 1 | 4 | 1 | 1 | 1 | NatureOptions |
| `MaxRainFxIntensity` | enum | 1 | 3 | 1 | 1 | 1 | NatureOptions |
| `EnableSnowOnGround` | boolean |  |  | true | true | true | NatureOptions |
| `AttackBlockMovements` | boolean |  |  | true | true | true | Character |
| `SurvivorHouseChance` | enum | 1 | 7 | 3 | 3 | 3 | Meta |
| `VehicleStoryChance` | enum | 1 | 7 | 3 | 3 | 3 | Meta |
| `ZoneStoryChance` | enum | 1 | 7 | 3 | 3 | 3 | Meta |
| `AllClothesUnlocked` | boolean |  |  | false | false | false | Character |
| `EnableTaintedWaterText` | boolean |  |  | true | true | true | NatureOptions |
| `EnableVehicles` | boolean |  |  | true | true | true | Vehicle |
| `CarSpawnRate` | enum | 1 | 5 | 4 | 3 | 3 | Vehicle |
| `ZombieAttractionMultiplier` | double | 0 | 100 | 1 | 1 | 1 | Vehicle |
| `VehicleEasyUse` | boolean |  |  | false | false | false | Vehicle |
| `InitialGas` | enum | 1 | 6 | 3 | 2 | 2 | Vehicle |
| `FuelStationGasInfinite` | boolean |  |  | false | false | false | WorldOptions |
| `FuelStationGasMin` | double | 0 | 1 | 0 | 0 | 0 | WorldOptions |
| `FuelStationGasMax` | double | 0 | 1 | 0.7 | 0.8 | 0.8 | WorldOptions |
| `FuelStationGasEmptyChance` | integer | 0 | 100 | 20 | 20 | 20 | WorldOptions |
| `LockedCar` | enum | 1 | 6 | 4 | 4 | 4 | Vehicle |
| `CarGasConsumption` | double | 0 | 100 | 1 | 1 | 1 | Vehicle |
| `CarGeneralCondition` | enum | 1 | 5 | 3 | 3 | 3 | Vehicle |
| `CarDamageOnImpact` | enum | 1 | 5 | 3 | 3 | 3 | Vehicle |
| `DamageToPlayerFromHitByACar` | enum | 1 | 5 | 1 | 1 | 1 | Vehicle |
| `TrafficJam` | boolean |  |  | true | true | true | Vehicle |
| `CarAlarm` | enum | 1 | 6 | 4 | 3 | 3 | Vehicle |
| `PlayerDamageFromCrash` | boolean |  |  | true | true | true | Vehicle |
| `SirenShutoffHours` | double | 0 | 168 | 0 | 0 | 0 | Vehicle |
| `ChanceHasGas` | enum | 1 | 3 | 2 | 2 | 2 | Vehicle |
| `RecentlySurvivorVehicles` | enum | 1 | 4 | 3 | 2 | 2 | Vehicle |
| `MultiHitZombies` | boolean |  |  | false | false | false | Character |
| `RearVulnerability` | enum | 1 | 3 | 3 | 3 | 3 | Character |
| `SirenEffectsZombies` | boolean |  |  | true | true | true | Vehicle |
| `AnimalStatsModifier` | enum | 1 | 6 | 4 | 4 | 4 | Animal |
| `AnimalMetaStatsModifier` | enum | 1 | 6 | 4 | 4 | 4 |  |
| `AnimalPregnancyTime` | enum | 1 | 6 | 2 | 4 | 4 | Animal |
| `AnimalAgeModifier` | enum | 1 | 6 | 3 | 4 | 4 | Animal |
| `AnimalMilkIncModifier` | enum | 1 | 6 | 3 | 4 | 4 | Animal |
| `AnimalWoolIncModifier` | enum | 1 | 6 | 3 | 4 | 4 | Animal |
| `AnimalRanchChance` | enum | 1 | 7 | 7 | 5 | 5 | Animal |
| `AnimalGrassRegrowTime` | integer | 1 | 9999 | 240 | 240 | 240 | Animal |
| `AnimalMetaPredator` | boolean |  |  | false | false | false | Animal |
| `AnimalMatingSeason` | boolean |  |  | true | true | true | Animal |
| `AnimalEggHatch` | enum | 1 | 6 | 3 | 4 | 4 | Animal |
| `AnimalSoundAttractZombies` | boolean |  |  | false | true | true | Animal |
| `AnimalTrackChance` | enum | 1 | 6 | 4 | 4 | 4 | Animal |
| `AnimalPathChance` | enum | 1 | 6 | 4 | 4 | 4 | Animal |
| `MaximumRatIndex` | integer | 0 | 50 | 25 | 25 | 25 | NatureOptions |
| `DaysUntilMaximumRatIndex` | integer | 0 | 365 | 90 | 90 | 90 | NatureOptions |
| `MetaKnowledge` | enum | 1 | 3 | 3 | 3 | 3 | Meta |
| `SeeNotLearntRecipe` | boolean |  |  | true | true | true | Character |
| `MaximumLootedBuildingRooms` | integer | 0 | 200 | 50 | 50 | 50 | Loot |
| `EnablePoisoning` | enum | 1 | 3 | 1 | 1 | 1 | Character |
| `MaggotSpawn` | enum | 1 | 3 | 1 | 1 | 1 | Meta |
| `LightBulbLifespan` | double | 0 | 1000 | 1 | 2 | 2 | WorldOptions |
| `FishAbundance` | enum | 1 | 5 | 3 | 2 | 2 | NatureOptions |
| `LevelForMediaXPCutoff` | integer | 0 | 10 | 3 | 3 | 3 | Character |
| `LevelForDismantleXPCutoff` | integer | 0 | 10 | 0 | 0 | 0 | Character |
| `BloodSplatLifespanDays` | integer | 0 | 365 | 0 | 0 | 0 | Meta |
| `LiteratureCooldown` | integer | 1 | 365 | 90 | 45 | 45 | Character |
| `NegativeTraitsPenalty` | enum | 1 | 4 | 1 | 1 | 1 | Character |
| `MinutesPerPage` | double | 0 | 60 | 2 | 2 | 2 | Character |
| `KillInsideCrops` | boolean |  |  | true | true | true | NatureOptions |
| `PlantGrowingSeasons` | boolean |  |  | true | true | true | NatureOptions |
| `PlaceDirtAboveground` | boolean |  |  | false | false | false | NatureOptions |
| `FarmingSpeedNew` | double | 0.1 | 100 | 1 | 1 | 1 | NatureOptions |
| `FarmingAmountNew` | double | 0.1 | 10 | 1 | 1 | 1 | NatureOptions |
| `MaximumLooted` | integer | 0 | 200 | 50 | 25 | 25 | Loot |
| `DaysUntilMaximumLooted` | integer | 0 | 3650 | 90 | 90 | 90 | Loot |
| `RuralLooted` | double | 0 | 2 | 0.5 | 0.5 | 0.5 | Loot |
| `MaximumDiminishedLoot` | integer | 0 | 100 | 0 | 20 | 20 | Loot |
| `DaysUntilMaximumDiminishedLoot` | integer | 0 | 3650 | 3650 | 3650 | 3650 | Loot |
| `MuscleStrainFactor` | double | 0 | 10 | 1 | 0.7 | 0.7 | Character |
| `DiscomfortFactor` | double | 0 | 10 | 1 | 0.8 | 0.8 | Character |
| `WoundInfectionFactor` | double | 0 | 10 | 0 | 1 | 1 | Character |
| `NoBlackClothes` | boolean |  |  | true | true | true | Character |
| `EasyClimbing` | boolean |  |  | false | false | false | Character |
| `MaximumFireFuelHours` | integer | 1 | 168 | 8 | 8 | 8 | WorldOptions |
| `FirearmUseDamageChance` | enum | 1 | 3 | 2 | 2 | 2 | Character |
| `FirearmNoiseMultiplier` | double | 0.2 | 2 | 1 | 1 | 1 | Character |
| `FirearmJamMultiplier` | double | 0 | 10 | 0 | 1 | 1 | Character |
| `FirearmMoodleMultiplier` | double | 0 | 10 | 1 | 1 | 1 | Character |
| `FirearmWeatherMultiplier` | double | 0 | 10 | 1 | 1 | 1 | Character |
| `FirearmHeadGearEffect` | boolean |  |  | true | true | true | Character |
| `ClayLakeChance` | double | 0 | 1 | 0.05 | 0.05 | 0.05 | NatureOptions |
| `ClayRiverChance` | double | 0 | 1 | 0.05 | 0.05 | 0.05 | NatureOptions |
| `GeneratorTileRange` | integer | 1 | 100 | 20 | 20 | 20 | WorldOptions |
| `GeneratorVerticalPowerRange` | integer | 1 | 15 | 3 | 3 | 3 | WorldOptions |
| `Basement.SpawnFrequency` | enum | 1 | 7 | 4 | 4 | 4 | WorldOptions |
| `Map.AllowMiniMap` | boolean |  |  | false | false | false | Meta |
| `Map.AllowWorldMap` | boolean |  |  | true | true | true | Meta |
| `Map.MapAllKnown` | boolean |  |  | false | false | false | Meta |
| `Map.MapNeedsLight` | boolean |  |  | true | true | true | Meta |
| `MultiplierConfig.Global` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.GlobalToggle` | boolean |  |  | true | true | true | Character |
| `MultiplierConfig.Fitness` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Strength` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Sprinting` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Lightfoot` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Nimble` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Sneak` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Axe` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Blunt` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.SmallBlunt` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.LongBlade` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.SmallBlade` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Spear` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Maintenance` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Woodwork` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Cooking` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Farming` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Doctor` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Electricity` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.MetalWelding` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Mechanics` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Tailoring` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Aiming` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Reloading` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Fishing` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Trapping` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.PlantScavenging` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.FlintKnapping` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Masonry` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Pottery` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Carving` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Husbandry` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Tracking` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Blacksmith` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Butchering` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `MultiplierConfig.Glassmaking` | double | 0 | 1000 | 1 | 1 | 1 | Character |
| `ZombieConfig.PopulationMultiplier` | double | 0 | 4 | 0.65 | 0.65 | 0.65 | Zombie |
| `ZombieConfig.PopulationStartMultiplier` | double | 0 | 4 | 1 | 1 | 1 | Zombie |
| `ZombieConfig.PopulationPeakMultiplier` | double | 0 | 4 | 1.5 | 1.5 | 1.5 | Zombie |
| `ZombieConfig.PopulationPeakDay` | integer | 1 | 365 | 28 | 28 | 28 | Zombie |
| `ZombieConfig.RespawnHours` | double | 0 | 8760 | 72 | 0 | 0 | Zombie |
| `ZombieConfig.RespawnUnseenHours` | double | 0 | 8760 | 16 | 0 | 0 | Zombie |
| `ZombieConfig.RespawnMultiplier` | double | 0 | 1 | 0.1 | 0 | 0 | Zombie |
| `ZombieConfig.RedistributeHours` | double | 0 | 8760 | 12 | 12 | 12 | Zombie |
| `ZombieConfig.FollowSoundDistance` | integer | 10 | 1000 | 100 | 100 | 100 | Zombie |
| `ZombieConfig.RallyGroupSize` | integer | 0 | 1000 | 20 | 20 | 20 | Zombie |
| `ZombieConfig.RallyGroupSizeVariance` | integer | 0 | 100 | 50 | 50 | 50 | Zombie |
| `ZombieConfig.RallyTravelDistance` | integer | 5 | 50 | 20 | 20 | 20 | Zombie |
| `ZombieConfig.RallyGroupSeparation` | integer | 5 | 25 | 15 | 15 | 15 | Zombie |
| `ZombieConfig.RallyGroupRadius` | integer | 1 | 10 | 3 | 3 | 3 | Zombie |
| `ZombieConfig.ZombiesCountBeforeDelete` | integer | 0 | 5000 | 300 | 300 | 300 | Zombie |
| `ZombieLore.Speed` | enum | 1 | 4 | 2 | 4 | 4 | Zombie |
| `ZombieLore.SprinterPercentage` | integer | 0 | 100 | 33 | 0 | 0 | Zombie |
| `ZombieLore.Strength` | enum | 1 | 4 | 2 | 2 | 2 | Zombie |
| `ZombieLore.Toughness` | enum | 1 | 4 | 2 | 4 | 4 | Zombie |
| `ZombieLore.Transmission` | enum | 1 | 4 | 1 | 1 | 1 | Zombie |
| `ZombieLore.Mortality` | enum | 1 | 7 | 5 | 5 | 5 | Zombie |
| `ZombieLore.Reanimate` | enum | 1 | 6 | 3 | 3 | 3 | Zombie |
| `ZombieLore.Cognition` | enum | 1 | 4 | 3 | 3 | 3 | Zombie |
| `ZombieLore.DoorOpeningPercentage` | integer | 0 | 100 | 33 | 0 | 0 | Zombie |
| `ZombieLore.CrawlUnderVehicle` | enum | 1 | 7 | 5 | 5 | 5 | Zombie |
| `ZombieLore.Memory` | enum | 1 | 6 | 2 | 2 | 2 | Zombie |
| `ZombieLore.Sight` | enum | 1 | 5 | 2 | 5 | 5 | Zombie |
| `ZombieLore.Hearing` | enum | 1 | 5 | 2 | 5 | 5 | Zombie |
| `ZombieLore.SpottedLogic` | boolean |  |  | true | true | true | Zombie |
| `ZombieLore.ThumpNoChasing` | boolean |  |  | false | false | false | Zombie |
| `ZombieLore.ThumpOnConstruction` | boolean |  |  | true | true | true | Zombie |
| `ZombieLore.ActiveOnly` | enum | 1 | 3 | 1 | 1 | 1 | Zombie |
| `ZombieLore.TriggerHouseAlarm` | boolean |  |  | false | true | true | Zombie |
| `ZombieLore.ZombiesDragDown` | boolean |  |  | true | true | true | Zombie |
| `ZombieLore.ZombiesCrawlersDragDown` | boolean |  |  | false | false | false | Zombie |
| `ZombieLore.ZombiesFenceLunge` | boolean |  |  | true | true | true | Zombie |
| `ZombieLore.ZombiesArmorFactor` | double | 0 | 100 | 2 | 2 | 2 | Zombie |
| `ZombieLore.ZombiesMaxDefense` | integer | 0 | 100 | 85 | 85 | 85 | Zombie |
| `ZombieLore.ChanceOfAttachedWeapon` | integer | 0 | 100 | 6 | 6 | 6 | Zombie |
| `ZombieLore.ZombiesFallDamage` | double | 0 | 100 | 1 | 1 | 1 | Zombie |
| `ZombieLore.DisableFakeDead` | enum | 1 | 3 | 1 | 1 | 1 | Zombie |
| `ZombieLore.PlayerSpawnZombieRemoval` | enum | 1 | 4 | 1 | 1 | 1 | Zombie |
| `ZombieLore.FenceThumpersRequired` | integer | -1 | 100 | 50 | 25 | 25 | Meta |
| `ZombieLore.FenceDamageMultiplier` | double | 0.01 | 100 | 1 | 1 | 1 | Meta |

## Administration surface: 78 command entries, 92 names

September registry evidence, includes aliases and chat commands; all names/capabilities below are leads, not assertions of execution on 42.23. Console/RCON without slash; in-game chat with slash. Console has broad authority; RCON is not a per-user role interface and must remain private/local or through secured management transport. No public REST interface established. Native help varies by role and may omit implemented names or retain obsolete help. `list` reported both as animal-list command and connections alias; ambiguous mapping requires testing. The reported 92 names count is the published 78 + 14 explicit aliases; conflicting list alias is not counted again.

| Command | Alias(es) | Reported capability |
| --- | --- | --- |
| `grantadmin` |  | ChangeAccessLevel |
| `removeadmin` |  | ChangeAccessLevel |
| `setaccesslevel` |  | ChangeAccessLevel |
| `addsteamid` |  | ModifyNetworkUsers |
| `adduser` |  | ModifyNetworkUsers |
| `removesteamid` |  | ModifyNetworkUsers |
| `setpassword` |  | ModifyNetworkUsers |
| `addalltowhitelist` |  | ManipulateWhitelist |
| `addusertowhitelist` |  | ManipulateWhitelist |
| `removeuserfromwhitelist` |  | ManipulateWhitelist |
| `kickuser` | `kick` | KickUser |
| `banid` |  | BanUnbanUser |
| `banip` |  | BanUnbanUser |
| `banuser` |  | BanUnbanUser |
| `unbanid` |  | BanUnbanUser |
| `unbanip` |  | BanUnbanUser |
| `unbanuser` |  | BanUnbanUser |
| `voiceban` |  | BanUnbanUser |
| `connections` |  | SeePlayersConnected |
| `players` |  | SeePlayersConnected |
| `showoptions` |  | SeePublicServerOptions |
| `stats` |  | GetStatistic |
| `log` |  | DebugConsole |
| `clear` |  | LoginOnServer |
| `help` |  | LoginOnServer |
| `list` |  | LoginOnServer |
| `debugplayer` |  | ConnectWithDebug |
| `settimespeed` | `sts` | ConnectWithDebug |
| `additem` |  | AddItem |
| `addkey` |  | AddItem |
| `addxp` |  | AddXP |
| `removeitem` |  | EditItem |
| `addvehicle` |  | ManipulateVehicle |
| `teleport` | `tp` | TeleportToPlayer |
| `teleportplayer` | `tpp` | TeleportPlayerToAnotherPlayer |
| `teleportto` | `tpto` | TeleportToCoordinates |
| `godmode` | `godmod` | ToggleGodModHimself |
| `godmodeplayer` | `godmodplayer` | ToggleGodModEveryone |
| `invisible` |  | ToggleInvisibleHimself |
| `invisibleplayer` |  | ToggleInvisibleEveryone |
| `noclip` |  | ToggleNoclipHimself |
| `startrain` |  | StartStopRain |
| `startstorm` |  | StartStopRain |
| `stoprain` |  | StartStopRain |
| `stopweather` |  | StartStopRain |
| `thunder` |  | StartStopRain |
| `alarm` |  | MakeEventsAlarmGunshot |
| `chopper` |  | MakeEventsAlarmGunshot |
| `gunshot` |  | MakeEventsAlarmGunshot |
| `lightning` |  | MakeEventsAlarmGunshot |
| `createhorde` |  | CreateHorde |
| `createhorde2` |  | CreateHorde |
| `removezombies` |  | ManipulateZombie |
| `remove` |  | AnimalCheats |
| `addtosafehouse` |  | CanSetupSafehouses |
| `kickfromsafehouse` |  | CanSetupSafehouses |
| `releasesafehouse` |  | CanSetupSafehouses |
| `changeoption` |  | ChangeAndReloadServerOptions |
| `reloadoptions` |  | ChangeAndReloadServerOptions |
| `save` |  | SaveWorld |
| `worldgen` |  | SaveWorld |
| `quit` |  | QuitWorld |
| `reloadalllua` | `reloadluaall` | ReloadLuaFiles |
| `reloadlua` |  | ReloadLuaFiles |
| `checkmodsneedupdate` |  | ManipulateMods |
| `servermsg` |  | DisplayServerMessage |
| `removemapsymbolsforuser` |  | EditMapSymbols |
| `admin` | `a` | no named capability reported |
| `all` |  | no named capability reported |
| `card` |  | no named capability reported |
| `changepwd` |  | no named capability reported |
| `disconnect` |  | no named capability reported |
| `faction` | `f` | no named capability reported |
| `roll` |  | no named capability reported |
| `safehouse` | `sh` | no named capability reported |
| `say` | `s` | no named capability reported |
| `whisper` | `w` | no named capability reported |
| `yell` | `y` | no named capability reported |

### Operational semantics and capability boundaries

- Lifecycle: servermsg warns, save requests durable save, quit saves and exits. Verify completion via logs and exit; disconnect or timeout does not prove success or failure. stats selects none/file/console/all and period; players vs connections provide separate roster and connection data. checkmodsneedupdate reports via log, not necessarily RCON response. showoptions may expose sensitive configuration; restrict and sanitize.
- Role and account: adduser/setpassword/addsteamid manipulate access, grantadmin/removeadmin/setaccesslevel modify native rights; protected per-instance bootstrap, verify actor/target rights. Build 41 fixed access-level ladder, Build 42 roles with configurable named capabilities and custom roles. Default role leads banned, user, priority, observer, gm, moderator, admin; September table includes overseer but later 42.21 guide reports rejection despite stale help. Do not assume case folding or map PSMS roles directly; read actual role/capability matrix, protect admin availability and test privilege escalation prevention. In-game admin panel visibility depends on capability. Banned vs muted vs kicked vs whitelist removal not interchangeable.
- World tools: createhorde/createhorde2, removezombies, remove, worldgen, teleport variants, XP/items/vehicles, weather events are game-state mutations; separate from hosting permissions and log affected target. `remove` can operate broadly over loaded entities. Require explicit operation scope; avoid accidental destructive bulk action. No arbitrary setlua, no synthetic bulk additemall/addxpall/addalltraits, no setdefaultport hot operation; old removeuser, changepassword, stopstorm, coordinates, lootitem, replay, sendpulse are not supported by this registry. Do not assume self-target commands operate via RCON. Check `disconnect` context/authorization despite no named capability reported.
- changeoption/reloadoptions not proof of all settings live-applicable; compare desired config and runtime value, wait for restart where necessary. reloadlua/reloadalllua modifies code, not equivalent to normal settings reload. Chat-channel commands are not administrative permissions. Local client admin GUI, in-game command, stdin and RCON require separate equivalence tests.
- RCON network transport TCP and game UDP pair; password only does not establish encrypted transport. Avoid internet-exposed administrative access. Save/quit output, command escaping, multiline response, encoding, timeouts, failed/unknown/pending outcomes and session reconnection require validation.

## Mod activation and storage

Workshop app 108600 items (numeric IDs), internal mod IDs, map folders and dependency order are separate. [42.22.2 mod syntax](https://zomboid.ecstasyevrima.com/guides/build-42-mods-not-loading) and [CFTools](https://cftools.com/help/game-titles/project-zomboid-build-42-mods) report leading backslash before each Mod ID in 42, whereas [other host reference](https://www.hostforge.pro/wiki/project-zomboid/add-workshop-mods) uses bare ID; actual generated build syntax must be validated. 42.20 reportedly removed WorkshopID\\ModID entries. B41 flat vs B42 /42 and /common folders, mod.info id and require, ordered list, map mods before base map, already-generated chunk caveat. Do not reinstall automatically on startup without recording and governing potential Workshop updates. Align client/server mod manifests/checksum; preserve exact revision or report unavailable. Removing mods can orphan items/map data; test copy. Mod storage 42.23 uses getModStorage(), per-ID directories, cross-OS allowed separator characters, renamedFromId fallback; invalid ID raises warning and disables storage rather than prohibiting load. Retain previous and new directories, validate per-mod paths and alias collision, include separately in backup manifest; exact server storage paths/retention to inspect. [Publisher unsupported Java mods advisory](https://projectzomboid.com/blog/news/2026/10/a-note-on-java-mods-and-modding/) confirms internal Java not supported mod API. No mod redistribution, external code execution or auth bypass approved.

## Independent optional wrapper evidence

Pinned community wrapper, source inspection only. Build-time DepotDownloader (app and branch args) places binaries in image, unlike SteamCMD runtime/install; image tag/branch alone not exact manifest, and old legacy41 comment obsolete. Dockerfile Debian 12 slim, .NET 8 runtime for DepotDownloader, golang builder for rcon-cli 0.10.3, gosu 1.17, downloader 3.4.0, tini, jq, gettext, bundled runtime. Review license, dependencies, hashes and image redistribution before use. Six preset files (four stock-named + two custom) and Custom option; selected file copied on first boot only; don't distribute bundled game presets. Native variant and optional wrapper defaults distinct. INI and Lua generated only if missing; env changes generally do not update existing files. Never wipe volume to apply settings. Template substitution unescaped risk, fixed container and volume names, recursive ownership changes, argv/environment/RCON YAML secrets. Compose maps two UDP ports, TCP RCON on 127.0.0.1, named volume /home/pzuser/Zomboid, unless-stopped, 100s stop grace. Entrypoint RCON save then quit; failed RCON falls back to TERM despite README guarantee, so record uncertain save. Healthcheck pgrep only, not playable world. Backup script assumes already stopped and hard-coded volume, copies to tar.gz and deletes old archives after 7 days; no verification or restore. Start-if-down helper can override intentional stop; maintenance scripts need authorization, lock and state coordination. Pinned August wrapper misses current AntiCheatPacketRate; its 144 INI mappings are all among current 145 leads; its 270 Lua mappings match October's 269 paths + VERSION. 422 env assignments = 8 operational + 144 INI + 270 Lua. Five Docker build args PZ_APPID, PZ_BRANCH, GOSU_VERSION, DEPOT_DOWNLOADER_VERSION and RCON_VERSION (five total). 
### Exact explicit env keys

| Class | Names |
| --- | --- |
| Operational | `PZ_SERVERNAME`, `PUID`, `PGID`, `PZ_ADMIN_USERNAME`, `PZ_ADMIN_PASSWORD`, `MEMORY_XMX_GB`, `MEMORY_XMS_GB`, `PZ_SANDBOX_PRESET` |
| INI | `PZ_PVP`, `PZ_PVPLogToolChat`, `PZ_PVPLogToolFile`, `PZ_PauseEmpty`, `PZ_GlobalChat`, `PZ_ChatStreams`, `PZ_Open`, `PZ_ServerWelcomeMessage`, `PZ_DisplayUserName`, `PZ_ShowFirstAndLastName`, `PZ_UsernameDisguises`, `PZ_HideDisguisedUserName` |
| INI | `PZ_SwitchZombiesOwnershipEachUpdate`, `PZ_SpawnPoint`, `PZ_SafetySystem`, `PZ_ShowSafety`, `PZ_SafetyToggleTimer`, `PZ_SafetyCooldownTimer`, `PZ_SafetyDisconnectDelay`, `PZ_SpawnItems`, `PZ_DefaultPort`, `PZ_UDPPort`, `PZ_ResetID`, `PZ_Mods` |
| INI | `PZ_Map`, `PZ_DoLuaChecksum`, `PZ_DenyLoginOnOverloadedServer`, `PZ_Public`, `PZ_PublicName`, `PZ_PublicDescription`, `PZ_MaxPlayers`, `PZ_PingLimit`, `PZ_SafehousePreventsLootRespawn`, `PZ_DropOffWhiteListAfterDeath`, `PZ_NoFire`, `PZ_AnnounceDeath` |
| INI | `PZ_AnnounceAnimalDeath`, `PZ_SaveWorldEveryMinutes`, `PZ_PlayerSafehouse`, `PZ_AdminSafehouse`, `PZ_SafehouseAllowTrepass`, `PZ_SafehouseAllowFire`, `PZ_SafehouseAllowLoot`, `PZ_SafehouseAllowRespawn`, `PZ_SafehouseDaySurvivedToClaim`, `PZ_SafeHouseRemovalTime`, `PZ_SafehouseAllowNonResidential`, `PZ_SafehouseDisableDisguises` |
| INI | `PZ_MaxSafezoneSize`, `PZ_AllowDestructionBySledgehammer`, `PZ_SledgehammerOnlyInSafehouse`, `PZ_War`, `PZ_WarStartDelay`, `PZ_WarDuration`, `PZ_WarSafehouseHitPoints`, `PZ_ServerPlayerID`, `PZ_RCONPort`, `PZ_RCONPassword`, `PZ_DiscordEnable`, `PZ_DiscordToken` |
| INI | `PZ_DiscordChatChannel`, `PZ_DiscordLogChannel`, `PZ_DiscordCommandChannel`, `PZ_WebhookAddress`, `PZ_Password`, `PZ_MaxAccountsPerUser`, `PZ_AllowCoop`, `PZ_SleepAllowed`, `PZ_SleepNeeded`, `PZ_KnockedDownAllowed`, `PZ_SneakModeHideFromOtherPlayers`, `PZ_UltraSpeedDoesnotAffectToAnimals` |
| INI | `PZ_WorkshopItems`, `PZ_SteamScoreboard`, `PZ_SteamVAC`, `PZ_UPnP`, `PZ_VoiceEnable`, `PZ_VoiceMinDistance`, `PZ_VoiceMaxDistance`, `PZ_Voice3D`, `PZ_SpeedLimit`, `PZ_LoginQueueEnabled`, `PZ_LoginQueueConnectTimeout`, `PZ_server_browser_announced_ip` |
| INI | `PZ_PlayerRespawnWithSelf`, `PZ_PlayerRespawnWithOther`, `PZ_FastForwardMultiplier`, `PZ_DisableSafehouseWhenOwnerConnected`, `PZ_Faction`, `PZ_FactionDaySurvivedToCreate`, `PZ_FactionPlayersRequiredForTag`, `PZ_DisableRadioStaff`, `PZ_DisableRadioAdmin`, `PZ_DisableRadioGM`, `PZ_DisableRadioOverseer`, `PZ_DisableRadioModerator` |
| INI | `PZ_DisableRadioInvisible`, `PZ_ClientCommandFilter`, `PZ_ClientActionLogs`, `PZ_PerkLogs`, `PZ_ItemNumbersLimitPerContainer`, `PZ_BloodSplatLifespanDays`, `PZ_AllowNonAsciiUsername`, `PZ_BanKickGlobalSound`, `PZ_RemovePlayerCorpsesOnCorpseRemoval`, `PZ_TrashDeleteAll`, `PZ_PVPMeleeWhileHitReaction`, `PZ_MouseOverToSeeDisplayName` |
| INI | `PZ_HidePlayersBehindYou`, `PZ_PVPMeleeDamageModifier`, `PZ_PVPFirearmDamageModifier`, `PZ_CarEngineAttractionModifier`, `PZ_PlayerBumpPlayer`, `PZ_MapRemotePlayerVisibility`, `PZ_BackupsCount`, `PZ_BackupsOnStart`, `PZ_BackupsOnVersionChange`, `PZ_BackupsPeriod`, `PZ_DisableVehicleTowing`, `PZ_DisableTrailerTowing` |
| INI | `PZ_DisableBurntTowing`, `PZ_BadWordListFile`, `PZ_GoodWordListFile`, `PZ_BadWordPolicy`, `PZ_BadWordReplacement`, `PZ_AntiCheatSafety`, `PZ_AntiCheatSpeed`, `PZ_AntiCheatNoClip`, `PZ_AntiCheatHit`, `PZ_AntiCheatPacketException`, `PZ_AntiCheatPermission`, `PZ_AntiCheatXP` |
| INI | `PZ_AntiCheatSafeHouse`, `PZ_AntiCheatPlayer`, `PZ_AntiCheatChecksum`, `PZ_MultiplayerStatisticsPeriod`, `PZ_DisableScoreboard`, `PZ_HideAdminsInPlayerList`, `PZ_MaxPacketsPerSecond`, `PZ_ShowCoordinates`, `PZ_Seed`, `PZ_UsePhysicsHitReaction`, `PZ_ChatMessageCharacterLimit`, `PZ_ChatMessageSlowModeTime` |
| Lua | `PZ_SBX_VERSION`, `PZ_SBX_Zombies`, `PZ_SBX_Distribution`, `PZ_SBX_ZombieVoronoiNoise`, `PZ_SBX_ZombieRespawn`, `PZ_SBX_ZombieMigrate`, `PZ_SBX_DayLength`, `PZ_SBX_StartYear`, `PZ_SBX_StartMonth`, `PZ_SBX_StartDay`, `PZ_SBX_StartTime`, `PZ_SBX_DayNightCycle` |
| Lua | `PZ_SBX_ClimateCycle`, `PZ_SBX_FogCycle`, `PZ_SBX_WaterShut`, `PZ_SBX_ElecShut`, `PZ_SBX_AlarmDecay`, `PZ_SBX_WaterShutModifier`, `PZ_SBX_ElecShutModifier`, `PZ_SBX_AlarmDecayModifier`, `PZ_SBX_FoodLootNew`, `PZ_SBX_LiteratureLootNew`, `PZ_SBX_SkillBookLoot`, `PZ_SBX_RecipeResourceLoot` |
| Lua | `PZ_SBX_MedicalLootNew`, `PZ_SBX_SurvivalGearsLootNew`, `PZ_SBX_CannedFoodLootNew`, `PZ_SBX_WeaponLootNew`, `PZ_SBX_RangedWeaponLootNew`, `PZ_SBX_AmmoLootNew`, `PZ_SBX_MechanicsLootNew`, `PZ_SBX_OtherLootNew`, `PZ_SBX_ClothingLootNew`, `PZ_SBX_ContainerLootNew`, `PZ_SBX_KeyLootNew`, `PZ_SBX_MediaLootNew` |
| Lua | `PZ_SBX_MementoLootNew`, `PZ_SBX_CookwareLootNew`, `PZ_SBX_MaterialLootNew`, `PZ_SBX_FarmingLootNew`, `PZ_SBX_ToolLootNew`, `PZ_SBX_RollsMultiplier`, `PZ_SBX_LootItemRemovalList`, `PZ_SBX_RemoveStoryLoot`, `PZ_SBX_RemoveZombieLoot`, `PZ_SBX_ZombiePopLootEffect`, `PZ_SBX_InsaneLootFactor`, `PZ_SBX_ExtremeLootFactor` |
| Lua | `PZ_SBX_RareLootFactor`, `PZ_SBX_NormalLootFactor`, `PZ_SBX_CommonLootFactor`, `PZ_SBX_AbundantLootFactor`, `PZ_SBX_Temperature`, `PZ_SBX_Rain`, `PZ_SBX_ErosionSpeed`, `PZ_SBX_ErosionDays`, `PZ_SBX_Farming`, `PZ_SBX_CompostTime`, `PZ_SBX_StatsDecrease`, `PZ_SBX_NatureAbundance` |
| Lua | `PZ_SBX_Alarm`, `PZ_SBX_LockedHouses`, `PZ_SBX_StarterKit`, `PZ_SBX_Nutrition`, `PZ_SBX_FoodRotSpeed`, `PZ_SBX_FridgeFactor`, `PZ_SBX_SeenHoursPreventLootRespawn`, `PZ_SBX_HoursForLootRespawn`, `PZ_SBX_MaxItemsForLootRespawn`, `PZ_SBX_ConstructionPreventsLootRespawn`, `PZ_SBX_WorldItemRemovalList`, `PZ_SBX_HoursForWorldItemRemoval` |
| Lua | `PZ_SBX_ItemRemovalListBlacklistToggle`, `PZ_SBX_TimeSinceApo`, `PZ_SBX_PlantResilience`, `PZ_SBX_PlantAbundance`, `PZ_SBX_EndRegen`, `PZ_SBX_Helicopter`, `PZ_SBX_MetaEvent`, `PZ_SBX_SleepingEvent`, `PZ_SBX_GeneratorFuelConsumption`, `PZ_SBX_GeneratorSpawning`, `PZ_SBX_AnnotatedMapChance`, `PZ_SBX_CharacterFreePoints` |
| Lua | `PZ_SBX_ConstructionBonusPoints`, `PZ_SBX_NightDarkness`, `PZ_SBX_NightLength`, `PZ_SBX_BoneFracture`, `PZ_SBX_InjurySeverity`, `PZ_SBX_HoursForCorpseRemoval`, `PZ_SBX_DecayingCorpseHealthImpact`, `PZ_SBX_ZombieHealthImpact`, `PZ_SBX_BloodLevel`, `PZ_SBX_ClothingDegradation`, `PZ_SBX_FireSpread`, `PZ_SBX_DaysForRottenFoodRemoval` |
| Lua | `PZ_SBX_AllowExteriorGenerator`, `PZ_SBX_MaxFogIntensity`, `PZ_SBX_MaxRainFxIntensity`, `PZ_SBX_EnableSnowOnGround`, `PZ_SBX_AttackBlockMovements`, `PZ_SBX_SurvivorHouseChance`, `PZ_SBX_VehicleStoryChance`, `PZ_SBX_ZoneStoryChance`, `PZ_SBX_AllClothesUnlocked`, `PZ_SBX_EnableTaintedWaterText`, `PZ_SBX_EnableVehicles`, `PZ_SBX_CarSpawnRate` |
| Lua | `PZ_SBX_ZombieAttractionMultiplier`, `PZ_SBX_VehicleEasyUse`, `PZ_SBX_InitialGas`, `PZ_SBX_FuelStationGasInfinite`, `PZ_SBX_FuelStationGasMin`, `PZ_SBX_FuelStationGasMax`, `PZ_SBX_FuelStationGasEmptyChance`, `PZ_SBX_LockedCar`, `PZ_SBX_CarGasConsumption`, `PZ_SBX_CarGeneralCondition`, `PZ_SBX_CarDamageOnImpact`, `PZ_SBX_DamageToPlayerFromHitByACar` |
| Lua | `PZ_SBX_TrafficJam`, `PZ_SBX_CarAlarm`, `PZ_SBX_PlayerDamageFromCrash`, `PZ_SBX_SirenShutoffHours`, `PZ_SBX_ChanceHasGas`, `PZ_SBX_RecentlySurvivorVehicles`, `PZ_SBX_MultiHitZombies`, `PZ_SBX_RearVulnerability`, `PZ_SBX_SirenEffectsZombies`, `PZ_SBX_AnimalStatsModifier`, `PZ_SBX_AnimalMetaStatsModifier`, `PZ_SBX_AnimalPregnancyTime` |
| Lua | `PZ_SBX_AnimalAgeModifier`, `PZ_SBX_AnimalMilkIncModifier`, `PZ_SBX_AnimalWoolIncModifier`, `PZ_SBX_AnimalRanchChance`, `PZ_SBX_AnimalGrassRegrowTime`, `PZ_SBX_AnimalMetaPredator`, `PZ_SBX_AnimalMatingSeason`, `PZ_SBX_AnimalEggHatch`, `PZ_SBX_AnimalSoundAttractZombies`, `PZ_SBX_AnimalTrackChance`, `PZ_SBX_AnimalPathChance`, `PZ_SBX_MaximumRatIndex` |
| Lua | `PZ_SBX_DaysUntilMaximumRatIndex`, `PZ_SBX_MetaKnowledge`, `PZ_SBX_SeeNotLearntRecipe`, `PZ_SBX_MaximumLootedBuildingRooms`, `PZ_SBX_EnablePoisoning`, `PZ_SBX_MaggotSpawn`, `PZ_SBX_LightBulbLifespan`, `PZ_SBX_FishAbundance`, `PZ_SBX_LevelForMediaXPCutoff`, `PZ_SBX_LevelForDismantleXPCutoff`, `PZ_SBX_BloodSplatLifespanDays`, `PZ_SBX_LiteratureCooldown` |
| Lua | `PZ_SBX_NegativeTraitsPenalty`, `PZ_SBX_MinutesPerPage`, `PZ_SBX_KillInsideCrops`, `PZ_SBX_PlantGrowingSeasons`, `PZ_SBX_PlaceDirtAboveground`, `PZ_SBX_FarmingSpeedNew`, `PZ_SBX_FarmingAmountNew`, `PZ_SBX_MaximumLooted`, `PZ_SBX_DaysUntilMaximumLooted`, `PZ_SBX_RuralLooted`, `PZ_SBX_MaximumDiminishedLoot`, `PZ_SBX_DaysUntilMaximumDiminishedLoot` |
| Lua | `PZ_SBX_MuscleStrainFactor`, `PZ_SBX_DiscomfortFactor`, `PZ_SBX_WoundInfectionFactor`, `PZ_SBX_NoBlackClothes`, `PZ_SBX_EasyClimbing`, `PZ_SBX_MaximumFireFuelHours`, `PZ_SBX_FirearmUseDamageChance`, `PZ_SBX_FirearmNoiseMultiplier`, `PZ_SBX_FirearmJamMultiplier`, `PZ_SBX_FirearmMoodleMultiplier`, `PZ_SBX_FirearmWeatherMultiplier`, `PZ_SBX_FirearmHeadGearEffect` |
| Lua | `PZ_SBX_ClayLakeChance`, `PZ_SBX_ClayRiverChance`, `PZ_SBX_GeneratorTileRange`, `PZ_SBX_GeneratorVerticalPowerRange`, `PZ_SBX_Basement_SpawnFrequency`, `PZ_SBX_Map_AllowMiniMap`, `PZ_SBX_Map_AllowWorldMap`, `PZ_SBX_Map_MapAllKnown`, `PZ_SBX_Map_MapNeedsLight`, `PZ_SBX_ZombieLore_Speed`, `PZ_SBX_ZombieLore_SprinterPercentage`, `PZ_SBX_ZombieLore_Strength` |
| Lua | `PZ_SBX_ZombieLore_Toughness`, `PZ_SBX_ZombieLore_Transmission`, `PZ_SBX_ZombieLore_Mortality`, `PZ_SBX_ZombieLore_Reanimate`, `PZ_SBX_ZombieLore_Cognition`, `PZ_SBX_ZombieLore_DoorOpeningPercentage`, `PZ_SBX_ZombieLore_CrawlUnderVehicle`, `PZ_SBX_ZombieLore_Memory`, `PZ_SBX_ZombieLore_Sight`, `PZ_SBX_ZombieLore_Hearing`, `PZ_SBX_ZombieLore_SpottedLogic`, `PZ_SBX_ZombieLore_ThumpNoChasing` |
| Lua | `PZ_SBX_ZombieLore_ThumpOnConstruction`, `PZ_SBX_ZombieLore_ActiveOnly`, `PZ_SBX_ZombieLore_TriggerHouseAlarm`, `PZ_SBX_ZombieLore_ZombiesDragDown`, `PZ_SBX_ZombieLore_ZombiesCrawlersDragDown`, `PZ_SBX_ZombieLore_ZombiesFenceLunge`, `PZ_SBX_ZombieLore_ZombiesArmorFactor`, `PZ_SBX_ZombieLore_ZombiesMaxDefense`, `PZ_SBX_ZombieLore_ChanceOfAttachedWeapon`, `PZ_SBX_ZombieLore_ZombiesFallDamage`, `PZ_SBX_ZombieLore_DisableFakeDead`, `PZ_SBX_ZombieLore_PlayerSpawnZombieRemoval` |
| Lua | `PZ_SBX_ZombieLore_FenceThumpersRequired`, `PZ_SBX_ZombieLore_FenceDamageMultiplier`, `PZ_SBX_ZombieConfig_PopulationMultiplier`, `PZ_SBX_ZombieConfig_PopulationStartMultiplier`, `PZ_SBX_ZombieConfig_PopulationPeakMultiplier`, `PZ_SBX_ZombieConfig_PopulationPeakDay`, `PZ_SBX_ZombieConfig_RespawnHours`, `PZ_SBX_ZombieConfig_RespawnUnseenHours`, `PZ_SBX_ZombieConfig_RespawnMultiplier`, `PZ_SBX_ZombieConfig_RedistributeHours`, `PZ_SBX_ZombieConfig_FollowSoundDistance`, `PZ_SBX_ZombieConfig_RallyGroupSize` |
| Lua | `PZ_SBX_ZombieConfig_RallyGroupSizeVariance`, `PZ_SBX_ZombieConfig_RallyTravelDistance`, `PZ_SBX_ZombieConfig_RallyGroupSeparation`, `PZ_SBX_ZombieConfig_RallyGroupRadius`, `PZ_SBX_ZombieConfig_ZombiesCountBeforeDelete`, `PZ_SBX_MultiplierConfig_Global`, `PZ_SBX_MultiplierConfig_GlobalToggle`, `PZ_SBX_MultiplierConfig_Fitness`, `PZ_SBX_MultiplierConfig_Strength`, `PZ_SBX_MultiplierConfig_Sprinting`, `PZ_SBX_MultiplierConfig_Lightfoot`, `PZ_SBX_MultiplierConfig_Nimble` |
| Lua | `PZ_SBX_MultiplierConfig_Sneak`, `PZ_SBX_MultiplierConfig_Axe`, `PZ_SBX_MultiplierConfig_Blunt`, `PZ_SBX_MultiplierConfig_SmallBlunt`, `PZ_SBX_MultiplierConfig_LongBlade`, `PZ_SBX_MultiplierConfig_SmallBlade`, `PZ_SBX_MultiplierConfig_Spear`, `PZ_SBX_MultiplierConfig_Maintenance`, `PZ_SBX_MultiplierConfig_Woodwork`, `PZ_SBX_MultiplierConfig_Cooking`, `PZ_SBX_MultiplierConfig_Farming`, `PZ_SBX_MultiplierConfig_Doctor` |
| Lua | `PZ_SBX_MultiplierConfig_Electricity`, `PZ_SBX_MultiplierConfig_MetalWelding`, `PZ_SBX_MultiplierConfig_Mechanics`, `PZ_SBX_MultiplierConfig_Tailoring`, `PZ_SBX_MultiplierConfig_Aiming`, `PZ_SBX_MultiplierConfig_Reloading`, `PZ_SBX_MultiplierConfig_Fishing`, `PZ_SBX_MultiplierConfig_Trapping`, `PZ_SBX_MultiplierConfig_PlantScavenging`, `PZ_SBX_MultiplierConfig_FlintKnapping`, `PZ_SBX_MultiplierConfig_Masonry`, `PZ_SBX_MultiplierConfig_Pottery` |
| Lua | `PZ_SBX_MultiplierConfig_Carving`, `PZ_SBX_MultiplierConfig_Husbandry`, `PZ_SBX_MultiplierConfig_Tracking`, `PZ_SBX_MultiplierConfig_Blacksmith`, `PZ_SBX_MultiplierConfig_Butchering`, `PZ_SBX_MultiplierConfig_Glassmaking` |

Alternative [LinuxGSM PZ server](https://linuxgsm.com/servers/pzserver/) provides install, start/stop, monitor, update and backup, separate optional supervisor with own dependencies and semantics. No wrapper/restart authority assumed. Review exact version source before adoption.

## Required direct validation

Acquire authorized release package into external isolated non-Git storage later; record actual manifest, platform, launcher, runtime/JVM, generated INI/Lua/spawn schemas and current help; cross-check all 145 keys, 269 sandbox paths and enum label maps, roles, scripts, versioned compatibility, effective precedence, runtime changes, client joins and mod revisions. Test Steam and no-Steam separately, discover current Mac/32-bit and GOG support where applicable; do not claim console/PS3 compatibility. Inspect account DB / world DB schemas and WAL/sidecars, native backup contents and retention, live/stop consistency, save-quit and fallback behavior, restore full matching identity on isolated staging, old-build and unavailable-depot rollback limits, privacy and license boundaries. Measure resource demand by real world size, mod set, exploration, player count and JVM overhead; no published guaranteed current capacity or server-system minimum identified. Documentary pass completed with unknowns preserved, not runtime certification.
