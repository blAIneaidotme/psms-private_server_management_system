# PSMS — Conan Exiles configuration and administration evidence catalogue

**Observed:** 2026-12-17. **Status:** Documentary discovery; not a generated configuration schema, runtime validation, integration or implementation approval.

## Evidence and edition boundary

The current [Conan Exiles Enhanced server-settings reference](https://exiles-enhanced.inflexion.io/servers/settings/) was retrieved and parsed for heading identifiers and structured metadata. The observed HTML SHA-256 is `e330d0fffb8cff01aaf0d1ecd783baa4cb532d6bd79af9af118a47863a0f25fe`; this is a local observation fingerprint, not a game version or upstream release identifier. There are 219 distinct documented heading entries, with 6 marked restart-required, 213 marked not restart-required, 133 containing a Default field (including blank fields), 72 containing a Relies on field, 27 designated BP (Blueprint), and 11 pattern entries. Counts describe this documentation snapshot; the source itself is not exhaustive. No actual engine binaries, generated INIs or mod assemblies were inspected for this catalogue.

Enhanced (UE5) and Legacy (UE4) cannot be treated as the same profile. The catalogue below is for **Enhanced**, not a guarantee for Legacy; some entries are inherited or may have context-dependent effects. Do not silently normalize capitalization, spelling, numeric literal suffixes or patterned names. Do not expand pattern entries into fabricated keys. “—” means the field was not documented; “(blank)” means present but empty. BP means the author marked the setting as a Blueprint setting, not that PSMS has verified Blueprint access. Neither an entry without restart requirement nor a reported default implies a successful live write, safe semantics, valid range, effective config persistence, or permission. Consult individual source sections for units, ranges, conditions, meaning and caveats; obtain generated profiles and validate typed values, actual state, precedence and persistence on the installed build before offering operational controls. Password defaults are not credentials.

## Enhanced settings catalogue

| # | Documented setting / pattern | Requires restart | Documented default | Documented dependency | BP |
|---:|---|---|---|---|---|
| 1 | `AdminPassword` | No | (blank) | — | — |
| 2 | `AllowBuildingAnywhere` | No | `FALSE` | — | — |
| 3 | `AllowedTimeUndermesh` | No | — | `bUndermeshDetectionEnabled` | — |
| 4 | `AllowFamilySharedAccount` | No | `TRUE` | — | — |
| 5 | `AltarModuleActiveTimeMultiplier` | No | `1.f` | — | — |
| 6 | `AmbientLifeEnabled` | Yes | `TRUE` | — | — |
| 7 | `AnimalPenCraftingTimeMultiplier` | No | `1.0f` | — | — |
| 8 | `AvatarDomeDamageMultiplier` | No | — | `!AvatarsDisabled` | Yes |
| 9 | `AvatarDomeDurationMultiplier` | No | — | `!AvatarsDisabled` | Yes |
| 10 | `AvatarLifetime` | No | `600.0f` | `!AvatarsDisabled` | — |
| 11 | `AvatarsDisabled` | No | `FALSE` | — | — |
| 12 | `AvatarSummoningTimeWeekday[Time]` | No | `0` | `!AvatarsDisabled, RestrictAvatarSummoningTime` | — |
| 13 | `AvatarSummoningTimeWeekend[Time]` | No | `0` | `!AvatarsDisabled, RestrictAvatarSummoningTime` | — |
| 14 | `AvatarSummonTime` | No | — | `!AvatarsDisabled` | — |
| 15 | `BuildFromStorageRadius` | No | — | — | — |
| 16 | `BuildingDamageMultiplier` | No | `1.0f` | — | — |
| 17 | `BuildingDecayTimeMultiplier` | No | `1.f` | `!DisableBuildingAbandonment` | — |
| 18 | `BuildingDecayTimePerScore` | No | — | `!DisableBuildingAbandonment` | — |
| 19 | `BuildingPickupEnabled` | No | — | — | — |
| 20 | `BuildingPreloadRadius` | No | — | — | — |
| 21 | `BuildingPVPWhitelist` | No | — | — | — |
| 22 | `BuildingReplicationDistance` | Yes | `Normal` | — | — |
| 23 | `BuildingValidationEnabled` | No | — | `StabilityLossMultiplier > 0` | — |
| 24 | `bUndermeshDetectionEnabled` | No | — | — | — |
| 25 | `CampsIgnoreLandclaim` | No | — | — | Yes |
| 26 | `CanDamagePlayerOwnedStructures` | No | `FALSE` | `PVPEnabled` | — |
| 27 | `CanImportDirectlyFromSameServer` | No | — | — | — |
| 28 | `CapCharacterLayoutScalarParams` | No | — | — | — |
| 29 | `ChatFloodControlAheadCounter` | No | — | — | — |
| 30 | `ChatHasGlobal` | No | `TRUE` | — | — |
| 31 | `ChatLocalRadius` | No | `5000.f` | — | — |
| 32 | `ChatMaxMessageLength` | No | `512` | — | — |
| 33 | `ClanMaxSize` | No | `30` | — | — |
| 34 | `ClientCatchUpTime` | No | `14.f` | — | — |
| 35 | `CombatModeModifier` | No | — | `PVPEnabled` | — |
| 36 | `ConciousnessDamageMultiplier` | No | — | — | — |
| 37 | `ContainersIgnoreOwnership` | No | `FALSE` | — | — |
| 38 | `CoopTetheringLimit` | No | `52000.0f` | — | — |
| 39 | `CorpsesPerPlayer` | No | — | — | — |
| 40 | `CraftFromStorageRadius` | No | — | — | — |
| 41 | `CraftingCostMultiplier` | No | `1.0f` | — | — |
| 42 | `CreativeModeServer` | No | `AdminOnly` | — | — |
| 43 | `CrossDesertOnce` | No | — | — | Yes |
| 44 | `DamageCooldownBeforeRescue` | No | — | — | — |
| 45 | `DawnDuskSpeedScale` | No | `1.f` | — | — |
| 46 | `DayCycleSpeedScale` | No | `1.f` | — | — |
| 47 | `DayTimeSpeedScale` | No | `1.f` | — | — |
| 48 | `DecayBonusTimeRate` | No | — | `!DisableBuildingAbandonment` | — |
| 49 | `DecayCleanupTimeMultiplier` | No | — | `!DisableBuildingAbandonment` | — |
| 50 | `DecayShowBuildingScore` | No | — | `!DisableBuildingAbandonment` | — |
| 51 | `DisableBuildingAbandonment` | Yes | `TRUE` | — | — |
| 52 | `DisableBuildingDuringTimeRestrictedPVP` | No | `FALSE` | `PVPEnabled, RestrictPVPBuildingDamageTime` | — |
| 53 | `DisableChatFormatting` | No | — | — | — |
| 54 | `DisableLandclaimNotifications` | No | `TRUE` | `!NoOwnership` | — |
| 55 | `DisableThrallDecay` | No | `TRUE` | — | — |
| 56 | `DisconnectionGraceTime` | No | — | `(?)EnableLoginQueue` | — |
| 57 | `DropEquipmentOnDeath` | No | `DropEverything` | — | — |
| 58 | `DurabilityMultiplier` | No | `1.0f` | — | — |
| 59 | `DynamicBuildingDamage` | No | `FALSE` | `PVPEnabled, CanDamagePlayerOwnedStructures` | — |
| 60 | `DynamicBuildingDamagePeriod` | No | `1800` | `PVPEnabled, CanDamagePlayerOwnedStructures, DynamicBuildingDamage` | — |
| 61 | `ElderThingsEnabled` | No | `TRUE` | `StormEnabled` | — |
| 62 | `ElderThingsIdleLifespan` | No | `30.f` | `StormEnabled, (ElderThingsEnabled` | — |
| 63 | `ElderThingSiegeBuildingSizeMultiplier` | No | `1.f` | `StormEnabled, SiegeElderThingsEnabled` | — |
| 64 | `ElderThingSiegeDamageMultiplier` | No | `1.f` | `StormEnabled` | — |
| 65 | `ElderThingSpawnRate` | No | `1.f` | `StormEnabled, ElderThingsEnabled` | — |
| 66 | `EnableBanCheck` | No | — | — | — |
| 67 | `EnableBuildingDestructionCapsules` | No | — | — | — |
| 68 | `EnableClanMarkers` | No | `TRUE` | — | — |
| 69 | `EnableFatalities` | No | `TRUE` | — | — |
| 70 | `EnableFollowerDbno` | No | `TRUE` | — | — |
| 71 | `EnableFollowerRescueInBuildExclusionZone` | No | — | — | — |
| 72 | `EnableFollowerRescueOnLandClaimOnly` | No | — | — | — |
| 73 | `EnableLoginQueue` | No | — | — | — |
| 74 | `EnableSandStorm` | No | `TRUE` | — | — |
| 75 | `EnableTargetLock` | No | `TRUE` | — | — |
| 76 | `EnableWhitelist` | No | `FALSE` | — | — |
| 77 | `EventLogPvECauserPrivacy` | No | `OwnersCanSee` | — | — |
| 78 | `EventLogPvPCauserPrivacy` | No | `AdminsCanSee` | — | — |
| 79 | `EventSystemEnabled` | No | — | — | — |
| 80 | `EverybodyCanLootCorpse` | No | `TRUE` | — | — |
| 81 | `FeatsBlacklist` | No | — | — | — |
| 82 | `FeedBoxRangeMultiplier` | No | `1.0f` | — | — |
| 83 | `FollowerRescueCooldown` | No | — | — | — |
| 84 | `FriendlyFireDamageMultiplier` | No | `0.25` | — | Yes |
| 85 | `FuelBurnTimeMultiplier` | No | `1.0f` | — | — |
| 86 | `HarvestAmountMultiplier` | No | `1` | — | — |
| 87 | `HealthbarVisibilityDistance` | No | `15000.0f` | — | — |
| 88 | `IPBlackList` | No | — | — | — |
| 89 | `IsLoadErrorsFatal` | No | `FALSE` | — | — |
| 90 | `ItemConvertionMultiplier` | No | `1.0f` | — | — |
| 91 | `ItemRepairDurabilityLossByRepairkitTier` | No | — | — | — |
| 92 | `ItemRepairDurabilityLossPenaltyChance` | No | — | — | — |
| 93 | `ItemRepairMinimumDurability` | No | — | — | — |
| 94 | `ItemSpoilRateScale` | No | `1` | — | — |
| 95 | `KickAFKPercentage` | No | — | — | — |
| 96 | `KickAFKTime` | No | — | — | — |
| 97 | `LandClaimRadiusMultiplier` | Yes | `1.0f` | `!NoOwnership` | — |
| 98 | `LogoutCharactersRemainInTheWorld` | No | `TRUE` | — | — |
| 99 | `LQAVPFadeTime` | No | — | `UseLocalQuadraticAngularVelocityPrediction` | — |
| 100 | `LQAVPMethod` | No | — | `UseLocalQuadraticAngularVelocityPrediction` | — |
| 101 | `LQAVPUseTime` | No | — | `UseLocalQuadraticAngularVelocityPrediction` | — |
| 102 | `MaxAllowedPing` | No | — | — | — |
| 103 | `MaxAmbushElderThings` | No | `200` | `StormEnabled, ElderThingsEnabled` | — |
| 104 | `MaxBuildingDecayTime` | No | — | `!DisableBuildingAbandonment` | — |
| 105 | `MaxDeathMapMarkers` | No | — | — | — |
| 106 | `MaxDecayTimeToAutoDemolish` | No | — | `!DisableBuildingAbandonment` | — |
| 107 | `MaxNudity` | No | `Full` | — | — |
| 108 | `MaxSiegeElderThings` | No | `5` | `StormEnabled, SiegeElderThingsEnabled` | — |
| 109 | `MinimumBuildingSizeToBeSieged` | No | `41` | `StormEnabled, SiegeElderThingsEnabled` | — |
| 110 | `MinimumStormDamageBuildingPieces` | No | `0` | `StormEnabled, StormBuildingDamageEnabled` | — |
| 111 | `MinionOverpopulationAllowed` | No | `10` | `UseMinionPopulationLimit` | — |
| 112 | `MinionOverpopulationCleanup` | No | `60` | `UseMinionPopulationLimit` | — |
| 113 | `MinionPopulationBaseValue` | No | `50` | `UseMinionPopulationLimit` | — |
| 114 | `MinionPopulationPerPlayer` | No | `5` | `UseMinionPopulationLimit` | — |
| 115 | `NetworkSimulatedSmoothRotationTimeWithLQAVP` | No | — | `UseLocalQuadraticAngularVelocityPrediction` | — |
| 116 | `NightTimeSpeedScale` | No | `1.f` | — | — |
| 117 | `NoOwnership` | Yes | `FALSE` | — | — |
| 118 | `NPCCorpseLifeTime` | No | — | — | — |
| 119 | `NPCDamageMultiplier` | No | `1` | — | Yes |
| 120 | `NPCDamageTakenMultiplier` | No | `1` | — | Yes |
| 121 | `NPCMaxSpawnCapMultiplier` | No | — | — | Yes |
| 122 | `NPCRespawnMultiplier` | No | `1` | — | Yes |
| 123 | `OfflinePlayersUnconsciousBodiesHours` | No | — | `LogoutCharactersRemainInTheWorld` | — |
| 124 | `OverrideDecayMaxBuildingPieces` | No | — | `!DisableBuildingAbandonment` | — |
| 125 | `OverrideDecayTime` | No | — | `!DisableBuildingAbandonment && OverrideDecayMaxBuildingPieces` | — |
| 126 | `PathFollowingSendsAngularVelocity` | No | — | — | — |
| 127 | `PersonalCraftFromStorageRadius` | No | — | — | — |
| 128 | `PlayerActiveHungerMultiplier` | No | `1` | — | Yes |
| 129 | `PlayerActiveThirstMultiplier` | No | `1` | — | Yes |
| 130 | `PlayerBuildingDamageMultiplier` | No | — | — | — |
| 131 | `PlayerCorpseLifeTime` | No | — | — | — |
| 132 | `PlayerCorruptionGainFromSorceryMultiplier` | No | `1.0f` | — | — |
| 133 | `PlayerCorruptionGainMultiplier` | No | `1.0f` | — | — |
| 134 | `PlayerDamageMultiplier` | No | `1` | — | Yes |
| 135 | `PlayerDamageTakenMultiplier` | No | `1` | — | Yes |
| 136 | `PlayerIdleHungerMultiplier` | No | `1` | — | Yes |
| 137 | `PlayerIdleThirstMultiplier` | No | `1` | — | Yes |
| 138 | `PlayerMovementAccelerationMultiplier` | No | — | — | Yes |
| 139 | `PlayerOfflineHungerMultiplier` | No | — | — | Yes |
| 140 | `PlayerOfflineThirstMultiplier` | No | — | — | Yes |
| 141 | `PlayerStaminaRegenSpeedScale` | No | — | — | — |
| 142 | `PlayerWaterMultiplier` | No | — | — | Yes |
| 143 | `PlayerXPCraftMultiplier` | No | `1` | — | Yes |
| 144 | `PlayerXPHarvestMultiplier` | No | `1` | — | Yes |
| 145 | `PlayerXPKillMultiplier` | No | `1` | — | Yes |
| 146 | `PlayerXPRateMultiplier` | No | `1` | — | Yes |
| 147 | `PlayerXPTimeMultiplier` | No | `1` | — | Yes |
| 148 | `PoiProtectionEnabled` | No | — | — | — |
| 149 | `PVPBuildingDamageEnabled[Weekday]` | No | `FALSE` | `PVPEnabled, RestrictPVPBuildingDamageTime` | — |
| 150 | `PVPBuildingDamageTime[Weekday]End` | No | `0` | `PVPEnabled, RestrictPVPBuildingDamageTime` | — |
| 151 | `PVPBuildingDamageTime[Weekday]Start` | No | `0` | `PVPEnabled, RestrictPVPBuildingDamageTime` | — |
| 152 | `PVPEnabled` | Yes | `FALSE` | — | — |
| 153 | `PVPEnabled[Weekday]` | No | `FALSE` | `PVPEnabled, RestrictPVPTime` | — |
| 154 | `PvPMountEnduranceDamageMultiplier` | No | — | — | Yes |
| 155 | `PVPTime[Weekday]End` | No | `0` | `PVPEnabled, RestrictPVPTime` | — |
| 156 | `PVPTime[Weekday]Start` | No | `0` | `PVPEnabled, RestrictPVPTime` | — |
| 157 | `RegionAllow[Region]` | No | `TRUE` | — | — |
| 158 | `RegionBlockList` | No | (blank) | — | — |
| 159 | `ResourceRespawnSpeedMultiplier` | No | `1` | — | — |
| 160 | `RestrictAvatarSummoningTime` | No | `FALSE` | `!AvatarsDisabled` | — |
| 161 | `RestrictPVPBuildingDamageTime` | No | `FALSE` | `PVPEnabled, CanDamagePlayerOwnedStructures` | — |
| 162 | `RestrictPVPTime` | No | `FALSE` | `PVPEnabled` | — |
| 163 | `ServerBlacklistedFeatIDs` | No | — | — | — |
| 164 | `ServerBuildingPVPWhitelistIDs` | No | — | `DisableBuildingDuringTimeRestrictedPVP` | — |
| 165 | `ServerMergeDestination` | No | — | `ServerMergeOutgoingTime > 0` | — |
| 166 | `ServerMergeOutgoingTime` | No | — | — | — |
| 167 | `ServerMessageOfTheDay` | No | (blank) | — | — |
| 168 | `ServerPassword` | No | (blank) | — | — |
| 169 | `ServerTransferEnabled` | No | — | — | — |
| 170 | `ServerTransferServersWhitelist` | No | — | `ServerTransferEnabled` | — |
| 171 | `ServerVoiceChat` | No | `Enabled` | — | — |
| 172 | `ShieldDurabilityMultiplier` | No | — | — | Yes |
| 173 | `ShowOnlinePlayers` | No | `ShowAll` | — | — |
| 174 | `SiegeElderThingMapMarkers` | No | `FALSE` | `StormEnabled, SiegeElderThingsEnabled` | — |
| 175 | `SiegeElderThingRespawnRate` | No | `1.f` | `StormEnabled, SiegeElderThingsEnabled` | — |
| 176 | `SiegeElderThingsEnabled` | No | `FALSE` | `StormEnabled` | — |
| 177 | `StabilityLossMultiplier` | No | `1.0f` | — | — |
| 178 | `StaminaCostMultiplier` | No | `1` | — | — |
| 179 | `StaminaExhaustionTime` | No | — | — | — |
| 180 | `StaminaMovingRegenRateMultiplier` | No | — | — | — |
| 181 | `StaminaOnConsumeRegenPause` | No | — | — | — |
| 182 | `StaminaOnExhaustionRegenPause` | No | — | — | — |
| 183 | `StaminaRegenerationTime` | No | — | — | — |
| 184 | `StaminaStaticRegenRateMultiplier` | No | — | — | — |
| 185 | `StormAccumulationTime` | No | `1.f` | `StormEnabled` | — |
| 186 | `StormBuildingAllowed` | No | `TRUE` | `StormEnabled` | — |
| 187 | `StormBuildingDamageEnabled` | No | `FALSE` | `StormEnabled` | — |
| 188 | `StormBuildingDamageMultiplier` | No | `1.f` | `StormEnabled, StormBuildingDamageEnabled` | — |
| 189 | `StormBuildingDamageRateMultiplier` | No | `1.f` | `StormEnabled, StormBuildingDamageEnabled` | — |
| 190 | `StormCooldown` | No | `105.f` | `StormEnabled` | — |
| 191 | `StormDissipationTime` | No | `1.f` | `StormEnabled` | — |
| 192 | `StormDuration` | No | `15.f` | `StormEnabled` | — |
| 193 | `StormEnabled` | No | `TRUE` | — | — |
| 194 | `StormEnduranceDrainMultiplier` | No | `0.f` | `StormEnabled` | — |
| 195 | `StormMapBlocker` | No | `TRUE` | `StormEnabled` | — |
| 196 | `StormMinimumOnlinePlayers` | No | `0` | `StormEnabled` | — |
| 197 | `StormTimeWeekday[Time]` | No | `0000 - 2359` | `StormEnabled` | — |
| 198 | `StormTimeWeekend[Time]` | No | `0000 - 2359` | `StormEnabled` | — |
| 199 | `SurgeDespawnTimer` | No | `90` | — | — |
| 200 | `SurgeSacrificeRequirementMultiplier` | No | `1.f` | — | — |
| 201 | `TetheringMaxLimit` | No | — | — | — |
| 202 | `TetheringMinLimit` | No | — | — | — |
| 203 | `TetheringRangeDelta` | No | — | — | — |
| 204 | `ThrallConversionMultiplier` | No | `1.0f` | — | — |
| 205 | `ThrallCorruptionRemovalMultiplier` | No | `1.0f` | — | — |
| 206 | `ThrallDamageToNPCsMultiplier` | No | `0.5f` | — | — |
| 207 | `ThrallDamageToPlayersMultiplier` | No | `0.5f` | — | — |
| 208 | `ThrallDecayTime` | No | `1296000` | `!DisableThrallDecay` | — |
| 209 | `ThrallExclusionRadius` | No | — | — | Yes |
| 210 | `ThrallMinDistanceAwayFromHome` | No | — | — | — |
| 211 | `ThrallScoutingTimeMinutes` | No | — | — | — |
| 212 | `ThrallTeleportingCooldown` | No | — | — | — |
| 213 | `UnconsciousTimeSeconds` | No | `10 * 60.0f` | — | — |
| 214 | `UseClientCatchUpTime` | No | `TRUE` | — | — |
| 215 | `UseLocalQuadraticAngularVelocityPrediction` | No | — | — | — |
| 216 | `UseMinionPopulationLimit` | No | `FALSE` | — | — |
| 217 | `ValidatePlayerStats` | No | — | — | — |
| 218 | `VaultRefreshDeviation` | No | `2` | — | — |
| 219 | `VaultRefreshTime` | No | `10` | — | — |

## Configuration outside the settings reference

| Surface | Documented or reported controls | Edition / verification boundary |
|---|---|---|
| SteamCMD | App 443030; anonymous distribution; default public Enhanced branch; `conan-exiles-legacy` branch for UE4; separately track server and client app/build IDs. | Official historical [technical manual](https://cdn.funcom.com/downloads/ConanExiles_TechManual.pdf), [SteamDB app/depots](https://steamdb.info/app/443030/depots/), community runtime notes. Anonymous availability does not grant redistribution rights. |
| Saved/config roots | `ConanSandbox/Saved/Config/WindowsServer/` and native Linux server config root (confirm generated paths and exact case). Files include `Engine.ini`, `ServerSettings.ini`, `Game.ini`, `Input.ini`. | Discover per profile; don't treat absence as error in every installation. |
| Engine.ini networking | `[URL]` `Port`; `[OnlineSubsystem]` `ServerName`, `ServerPassword`; `[OnlineSubsystemNull]` `GameServerQueryPort`; historic `[OnlineSubsystemSteam]` query placement is deprecated. | [Official dedicated-server page](https://www.conanexiles.com/dedicated-servers/). Game UDP 7777, derived game+1 pinger UDP 7778, query UDP 27015 defaults; preserve customized relationships. Legacy EGS mod download TCP at game+offset is conditional, not universal. |
| Game.ini | `[RconPlugin]` `RconEnabled`, `RconPassword`, `RconPort` (default 25575 TCP), reported `RconMaxKarma`; `[/Script/Engine.GameSession]` `MaxPlayers` (additional CLI/setting precedence needs validation). | [Official networking guide](https://www.conanexiles.com/dedicated-servers/) and pinned [community runtime notes](https://github.com/balnaimi/conan-exiles-server/blob/4cf865f6020e9fbf9948f2bdfdaee615b367fd97/research/runtime-configs/2026-06-19-enhanced-ue5-notes.md); wrong RCON section can be persisted but ineffective. |
| ServerSettings.ini | `[ServerSettings]` admin password and gameplay setting entries; preserve existing unknown keys and distinguish the documented ServerPassword entry from actual effective networking config. | Enhanced reference above; configuration precedence and runtime rewrites remain unverified. |
| Engine.ini migration | Remove stale `bUseBuildIdOverride`, `BuildIdOverride` overrides when diagnosed; `-MULTIHOME` and `-MULTIHOMEHTTP` need coherent bind choices for discovery/registration. | [Enhanced troubleshooting](https://exiles-enhanced.inflexion.io/servers/troubleshooting/). Do not indiscriminately reset other operator settings. |
| Regions | `[Regions]` `ExcludedRegions=IsleOfSiptah`; regions may be provided by mods. | [Enhanced regions](https://exiles-enhanced.inflexion.io/servers/regions/). Controls loaded/functional regions rather than the historical map selection; a disabled region may still appear visually. Confirm file placement and multiple-entry grammar. |
| Mod HTTP | Per-mod folder `ModHttp.ini`; `AllowedOrigin`, `DeniedOrigin` with scheme, host, port; quote origins because INI comments can interfere; no implicit permission; restart to apply. | [Enhanced Mod HTTP](https://exiles-enhanced.inflexion.io/servers/mod-http/). Match origin, not URL path; allowlist is not network isolation. |
| Launch metadata | Steam launch entries: Windows `ConanSandboxServer.exe`, Linux `ConanSandbox/Binaries/Linux/ConanSandboxServer`; CLI `-RconPort`; `-MULTIHOME`, `-MULTIHOMEHTTP`; historical capacity, log and map arguments vary. | [Steam app configuration](https://steamdb.info/app/443030/config/) and official docs; executable existence, wrapper behavior and supported CLI options not personally tested. |
| Mods | Steam Workshop app 440900 item IDs, ordered modlist and local pak support; preserve exact pak naming, edition-specific content and launcher-managed vs operator-managed list. | [Dedicated Server Launcher](https://forums.funcom.com/t/conan-exiles-dedicated-server-launcher-official-version-1-10-0-beta/21699), Enhanced troubleshooting. |
| Legacy saves/maps | Exiled Lands `game.db`, standalone Siptah `dlc_siptah.db`; legacy map selection and associated state/config are not equivalents of UE5 exclusions. | [UE4→UE5 migration](https://exiles-enhanced.inflexion.io/servers/ue4-ue5-migration/). Verify map selector and storage case in installed branch. |
| Enhanced saves | `game_0.db`; first start may copy/convert `game.db` if no Enhanced database exists. Linux filesystem is case-sensitive. | [Migration](https://exiles-enhanced.inflexion.io/servers/ue4-ue5-migration/) and [Linux](https://exiles-enhanced.inflexion.io/servers/linux/) docs. Explicitly choose source and destination; never infer upgrade approval from launch. |
| Launcher control | Scheduled update/restart, crash restart, grace/countdown, player-presence recognition, notification destinations, optional web control, backups/retention, affinity, priority. | Official launcher thread, version 1.10.0 observed; Windows-specific optional tooling and not a PSMS architectural decision. Verify version-specific backup selection (`game_0.db`) and authentication. |

### Changed settings identified by the May 2026 release

The publisher's Enhanced release notes identify additions including `CraftFromStorageRadius`, `BuildFromStorageRadius`, `PersonalCraftFromStorageRadius`, `BuildingReplicationDistance`, `CachedBuildingReplicationDistance`, and `bUndermeshDetectionEnabled`; removals include `ServerCommunity`, `IsVACEnabled`, `AllowedDistanceUndermeshSquared`, and `BarkeeperAbandonmentTimer`. A release-note entry not present in the reference headings is separate evidence, not proof that a user-settable INI key exists. Follower overpopulation cleanup may remove followers; do not change limits or enable automatic cleanup as an incidental migration step. Check the version-specific docs and generated state.

## RCON candidate command catalogue

Secondary evidence: [PlaTs Gaming CE Enhanced RCON Admin, command reference](https://github.com/PlaTlol/PlaTs-Gaming-CE-Enhanced-RCON-Admin/blob/main/RCON_Commands.md), author-reported production test on 2026-06-02. This list represents 25 reported command names; PSMS has not re-run them, cannot assert current exhaustive command coverage, and must not send destructive or unrestricted commands to probe availability. Use authenticated, private test deployments and read-only help/inspection where possible. RCON protocol availability does not imply compatible commands across games or releases.

| Command | Operational candidate / restriction |
|---|---|
| `listplayers` | Read roster; identify and protect player/account identifiers. |
| `kickplayer` | Authorized session removal; re-resolve target immediately. |
| `banplayer` | Authorized persistent access restriction; explicit target and reason. |
| `unbanplayer` | Explicit reversal by verified identity. |
| `listbans` | Read and reconcile access restrictions. |
| `whitelistplayer` | Access-list mutation subject to explicit authorization. |
| `unwhitelistplayer` | Access-list removal; verify resulting state. |
| `broadcast` | Operator announcements; do not include secrets. |
| `shutdown` | Graceful-stop candidate; verify process exit and state consistency. |
| `restart` | Lifecycle command; verify process ownership and avoid duplicate scheduler actions. |
| `GetServerSetting` | Read effective value where exposed; avoid secret output. |
| `SetServerSetting` | Restricted live-setting mutation; verify type, dependencies, readback and restart/persistence. |
| `buildingquery` | Query and destructive modes must be separated, not given blanket read authority. |
| `buildingdestroy` | Destructive world mutation; not routine administration. |
| `buildingcontribution` | Candidate diagnostic of building contribution data. |
| `getlandowner` | Candidate ownership lookup; handle player privacy. |
| `validateallbuildings` | Potentially expensive world validation; side effects and maintenance requirements unverified. |
| `exec` | Arbitrary server console capability; logs may hold output even when response reports success. No blanket authorization. |
| `con` | Player-context console capability; distinct token rules; no silent fallback or ambiguous target. No blanket authorization. |
| `dumpticks` | Diagnostic output; measure overhead and log retention. |
| `memreport` | Memory diagnostic; control frequency and report storage. |
| `memreportsilentevent` | Keyed memory diagnostic; verify actual behavior. |
| `netprofile` | Network profiling toggle; explicit resource/diagnostic authorization. |
| `sql` | Direct live-state access; exceptionally privileged; not an ordinary database abstraction or generic command UI. |
| `help` | Discover reported availability for the authenticated build; not confirmation of behavior. |

Important: player-context targeting reportedly requires resolving uniquely to the account token from the live roster, not character-name, positional index, User ID or numeric platform ID. Names with spaces require correct quoting; unsafe/ambiguous inputs must be rejected. No example player identifiers or credentials are retained here. Access-list commands have different identity rules. Command acceptance, reply, logs, durable state and actual effect are independent. No confirmed generic RCON save-now command in this evidence. In-game admin controls, console/CVars and remote commands are distinct surfaces. The 25 names are supplementary evidence, not 25 additional capability groups.

## Remaining evidence and storage

Legacy documentation is older; some historical settings and purge descriptions are stale, and a legacy wiki fetch returned 403. Build-specific Legacy generated settings and command surfaces, native Enhanced/Windows actual generated configuration, value ranges, defaults, effective readback, runtime versus disk behavior, loaded mod schema and command extensions, and command authorization tests remain explicit acceptance gaps. Do not acquire proprietary game binaries, paid client files, Workshop content or world/player data in a public Git repository. Use authorized acquisitions in separately owned runtime storage and private backups. This catalogue is documentary; no download, game deployment, account login or operational actions were performed on a game server.

See [capability inventory](CONAN-EXILES-CAPABILITY-INVENTORY.md) for edition distinctions, grouped operational requirements, source precedence and test obligations.
