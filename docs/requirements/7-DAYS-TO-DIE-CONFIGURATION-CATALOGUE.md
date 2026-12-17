# PSMS — 7 Days to Die server configuration, sandbox and administrative evidence catalogue

**Observed:** 2026-12-17. **Status:** documentary evidence, not installed server inspection, executable schema, gameplay implementation, or supported capability certification.

## Version and source integrity

Official stable release V3.5.0, December 9 2026; server app 294420 public/v3.5.0 build 27247313. The primary [V3.0 release note](https://support.7daystodie.com/hc/en-us/articles/50318172509972-V3-0-Dead-Hot-Summer-Release-Note) identifies 30 moved legacy fields; the [V3.1 release note](https://support.7daystodie.com/hc/en-us/articles/51930573217812-V3-1-0-Henpocalypse-Stable-Update-MP-Invite-Bug-Hotfixed) warns that old codes may reset one or more settings. Do not apply V3.0/3.4 tables as a V3.5 schema. These sources were read independently of the actual game installation; no binary, generated configuration, asset, source IL or game-derived gameplay implementation is included. This catalogue preserves management identifiers, numeric metadata and candidate restrictions only.

Evidence snapshots:
- [CubeCoders AMP configuration](https://github.com/CubeCoders/AMPTemplates/blob/ccadb04ad1885015b8220c5cdb4c1a3aa83aa24e/seven-days-to-dieconfig.json) (blob 3e9931abee26a5cbfc9b00cea5db962d12362970): mixed-era third-party manifest, 124 entries, 101 mapped XML attributes (all unique) and 23 manager-specific or unmapped entries. Its defaults are template values, **not stock defaults**. Do not copy the template or its UI; its identifiers are corroborating leads. [Launch profile](https://github.com/CubeCoders/AMPTemplates/blob/ccadb04ad1885015b8220c5cdb4c1a3aa83aa24e/seven-days-to-die.kvp) (same commit).
- [V3.4.0 b10 sandbox page research](https://github.com/hordeforge/7dtd-engine-research/blob/5f19e06abeae49129da4ba30b1efb932b56c4947/docs/gameplay/sandbox-options-page.md) (blob 4a354dfa3e16e32596cc3f7d0280042b1c18de49): independently reported 165 options, 65 value sets from client-side metadata; 3.4 changes to max-tier choices investigated by source authors. Not proof of all options being live-settable or server-enforced. [Older V3.0 sandbox report](https://github.com/Labyricorn/7D2D-Sandbox-Settings-Reports/blob/ddd238b9c64306ab76bed8f32807dea20f83006c/sandbox_settings_report.md) reports 150 rows; confirms format concept, not a version-independent mapping. 
- [V3.4 command catalogue](https://github.com/hordeforge/7dtd-engine-research/blob/5f19e06abeae49129da4ba30b1efb932b56c4947/docs/inventories/console-command-list.md) (blob 3f9c9b940160b475d53b884f6a895d7f7019a215): 194 name rows, 190 unique command classes, 4 explicitly labelled alias rows. No claim of all aliases or dedicated-callable commands.
- [V3.4 XML load table](https://github.com/hordeforge/7dtd-engine-research/blob/5f19e06abeae49129da4ba30b1efb932b56c4947/docs/inventories/xmlsToLoad.md) (blob 2e9a7833599355d38e204f3e7503245b7fcd4ef5): 50 entries, 7 boot, 43 send-to-client, 19 reload-eligible, 1 client-file flag; counts overlap. 
- [V3.4 GameStats/GamePrefs enum table](https://github.com/hordeforge/7dtd-engine-research/blob/5f19e06abeae49129da4ba30b1efb932b56c4947/docs/inventories/gamestats-gameprefs.md) (blob 685bf1c84a12ab26806ca1094c44802a4bfab9ae): 82/317 index rows including sentinels, internal/client-specific and not 399 supported management settings.
- [V3.4 stock evidence pin](https://github.com/hordeforge/7dtd-engine-research/blob/5f19e06abeae49129da4ba30b1efb932b56c4947/tools/data/stock_facts.json), author's recorded Linux server build 26310339, V3.4.0 b10, extraction November 5; V3.5 snapshot not yet present in that corpus. Older subsystem narratives explicitly marked V3.2 are used as candidates, not upgraded by assumption. The official support docs/patch notes take precedence.

## serverconfig.xml property leads

Actual filename is `serverconfig.xml`; root `ServerSettings`. Distinguish shipped root file from custom `-configfile` and startup overrides. The following 101 mapped property names from the community template span multiple releases, **not** a V3.5 schema. The input hints are the template hints only. Legacy list is authoritative for removed fields; names with no specific restriction require runtime verification. For real values use installed-version metadata, preserve XML encoding/unknowns/comments and exclude secrets from diagnostics. Do not populate vendor or template defaults automatically. Some fields (e.g. ControlPanel variants, dynamic mesh) are historical/conditional.

| XML name | Template input hint | Profile note |
|---|---|---|
| `ServerName` | text | Candidate; verify installed profile |
| `ServerDescription` | text | Candidate; verify installed profile |
| `ServerWebsiteURL` | text | Candidate; verify installed profile |
| `ServerPassword` | Password | Candidate; verify installed profile |
| `ServerLoginConfirmationText` | text | Candidate; verify installed profile |
| `Region` | enum | Candidate; verify installed profile |
| `Language` | text | Candidate; verify installed profile |
| `ServerPort` | text | Candidate; verify installed profile |
| `ServerVisibility` | enum | Candidate; verify installed profile |
| `ServerDisabledNetworkProtocols` | enum | Candidate; verify installed profile |
| `ServerMaxWorldTransferSpeedKiBs` | number | Candidate; verify installed profile |
| `ServerMaxPlayerCount` | number | Candidate; verify installed profile |
| `ServerReservedSlots` | number | Candidate; verify installed profile |
| `ServerReservedSlotsPermission` | number | Candidate; verify installed profile |
| `ServerAdminSlots` | number | Candidate; verify installed profile |
| `ServerAdminSlotsPermission` | number | Candidate; verify installed profile |
| `PersistentPlayerProfiles` | checkbox | Candidate; verify installed profile |
| `ControlPanelEnabled` | checkbox | Legacy/alias; verify |
| `ControlPanelPort` | number | Legacy/alias; verify |
| `ControlPanelPassword` | Password | Legacy/alias; verify |
| `WebDashboardUrl` | text | Candidate; verify installed profile |
| `EnableMapRendering` | checkbox | Candidate; verify installed profile |
| `TelnetEnabled` | text | Candidate; verify installed profile |
| `TelnetPort` | number | Candidate; verify installed profile |
| `TelnetPassword` | hidden | Candidate; verify installed profile |
| `TelnetFailedLoginLimit` | number | Candidate; verify installed profile |
| `TelnetFailedLoginsBlocktime` | number | Candidate; verify installed profile |
| `AdminFileName` | text | Candidate; verify installed profile |
| `UserDataFolder` | text | Candidate; verify installed profile |
| `SaveGameFolder` | text | Candidate; verify installed profile |
| `ServerAllowCrossplay` | checkbox | Candidate; verify installed profile |
| `EACEnabled` | checkbox | Candidate; verify installed profile |
| `HideCommandExecutionLog` | enum | Candidate; verify installed profile |
| `MaxUncoveredMapChunksPerPlayer` | number | Candidate; verify installed profile |
| `MaxChunkAge` | number | Candidate; verify installed profile |
| `SaveDataLimit` | number | Candidate; verify installed profile |
| `IgnoreEOSSanctions` | checkbox | Candidate; verify installed profile |
| `GameWorld` | text | Candidate; verify installed profile |
| `WorldGenSeed` | text | Candidate; verify installed profile |
| `WorldGenSize` | number | Candidate; verify installed profile |
| `GameName` | text | Candidate; verify installed profile |
| `GameMode` | text | Candidate; verify installed profile |
| `SandboxCode` | text | V3+ |
| `GameDifficulty` | enum | V3 removed/converted |
| `BlockDamagePlayer` | number | V3 removed/converted |
| `BlockDamageAI` | number | V3 removed/converted |
| `BlockDamageAIBM` | number | V3 removed/converted |
| `XPMultiplier` | number | V3 removed/converted |
| `PlayerSafeZoneLevel` | number | Candidate; verify installed profile |
| `PlayerSafeZoneHours` | number | Candidate; verify installed profile |
| `BuildCreate` | checkbox | Candidate; verify installed profile |
| `DayNightLength` | number | V3 removed/converted |
| `DayLightLength` | number | V3 removed/converted |
| `BiomeProgression` | checkbox | V3 removed/converted |
| `StormFreq` | number | V3 removed/converted |
| `DeathPenalty` | enum | V3 removed/converted |
| `DropOnDeath` | enum | V3 removed/converted |
| `DropOnQuit` | enum | V3 removed/converted |
| `BedrollDeadZoneSize` | number | Candidate; verify installed profile |
| `BedrollExpiryTime` | number | Candidate; verify installed profile |
| `AllowSpawnNearFriend` | enum | Candidate; verify installed profile |
| `AllowSpawnNearBackpack` | checkbox | Alpha 21.0–21.1 per template |
| `CameraRestrictionMode` | enum | Candidate; verify installed profile |
| `JarRefund` | enum | V3 removed/converted |
| `MaxSpawnedZombies` | number | Candidate; verify installed profile |
| `MaxSpawnedAnimals` | number | Candidate; verify installed profile |
| `ServerMaxAllowedViewDistance` | text | Candidate; verify installed profile |
| `MaxQueuedMeshLayers` | number | Candidate; verify installed profile |
| `EnemySpawnMode` | checkbox | V3 removed/converted |
| `EnemyDifficulty` | enum | V3 removed/converted |
| `ZombieFeralSense` | enum | V3 removed/converted |
| `ZombieMove` | enum | V3 removed/converted |
| `ZombieMoveNight` | enum | V3 removed/converted |
| `ZombieFeralMove` | enum | V3 removed/converted |
| `ZombieBMMove` | enum | V3 removed/converted |
| `AISmellMode` | enum | V3 removed/converted |
| `BloodMoonFrequency` | number | V3 removed/converted |
| `BloodMoonRange` | number | V3 removed/converted |
| `BloodMoonWarning` | number | V3 removed/converted |
| `BloodMoonEnemyCount` | number | V3 removed/converted |
| `LootAbundance` | number | V3 removed/converted |
| `LootRespawnDays` | number | V3 removed/converted |
| `AirDropFrequency` | number | V3 removed/converted |
| `AirDropMarker` | checkbox | V3 removed/converted |
| `PartySharedKillRange` | number | Candidate; verify installed profile |
| `PlayerKillingMode` | enum | Candidate; verify installed profile |
| `LandClaimCount` | number | Candidate; verify installed profile |
| `LandClaimSize` | number | Candidate; verify installed profile |
| `LandClaimDeadZone` | number | Candidate; verify installed profile |
| `LandClaimExpiryTime` | number | Candidate; verify installed profile |
| `LandClaimDecayMode` | enum | Candidate; verify installed profile |
| `LandClaimOnlineDurabilityModifier` | number | Candidate; verify installed profile |
| `LandClaimOfflineDurabilityModifier` | number | Candidate; verify installed profile |
| `LandClaimOfflineDelay` | number | Candidate; verify installed profile |
| `DynamicMeshEnabled` | checkbox | Version-dependent; V3.4 headless effect not established |
| `DynamicMeshLandClaimOnly` | checkbox | Version-dependent; V3.4 headless effect not established |
| `DynamicMeshLandClaimBuffer` | number | Version-dependent; V3.4 headless effect not established |
| `DynamicMeshMaxItemCache` | number | Version-dependent; V3.4 headless effect not established |
| `TwitchServerPermission` | number | Candidate; verify installed profile |
| `TwitchBloodMoonAllowed` | checkbox | Candidate; verify installed profile |
| `QuestProgressionDailyLimit` | number | V3 removed/converted |

Supplement not mapped directly under same names by AMP: `WebDashboardEnabled`, `WebDashboardPort`, `WebDashboardUrl` confirmed in official port/launcher docs and community WebAPI evidence; historical `ControlPanelEnabled`, `ControlPanelPort`, `ControlPanelPassword` are not equivalent without validation. Verify map rendering support independently. Manager-only fields (stream/channel, custom branch, mod-mode, uMod and legacy template switches) are not vanilla XML unless the actual build demonstrates otherwise.

## Legacy V2.6 → V3 settings conversion

The exact 30 identifiers listed in official release notes as removed or converted:
`GameDifficulty`, `BlockDamagePlayer`, `BlockDamageAI`, `BlockDamageAIBM`, `XPMultiplier`, `DayNightLength`, `DayLightLength`, `BiomeProgression`, `StormFreq`, `DeathPenalty`, `DropOnDeath`, `DropOnQuit`, `JarRefund`, `EnemySpawnMode`, `EnemyDifficulty`, `ZombieFeralSense`, `ZombieMove`, `ZombieMoveNight`, `ZombieFeralMove`, `ZombieBMMove`, `AISmellMode`, `BloodMoonFrequency`, `BloodMoonRange`, `BloodMoonWarning`, `BloodMoonEnemyCount`, `LootAbundance`, `LootRespawnDays`, `AirDropFrequency`, `AirDropMarker`, `QuestProgressionDailyLimit`.

The supported authoring route is the in-game Sandbox Options/preset editor, copy code, then install it as `SandboxCode`. Old lines may be ignored without preventing launch. Preserve original XML, compare actual loaded options, review unit conversions (e.g. percent configured as a ratio in a value set), and regenerate codes for version changes. V3.0 published Adventurer-equivalent code `AAAJABJACJADJARFBNC` is release-specific evidence, not a V3.5 default guarantee. V3.1 splits enemy/animal density and respawn by day/night, adds chicken/infection/hunger/thirst/stack options; 3.4 changes the maximum-tier default and value-index mapping. Prefer a validated installed-build lookup to any hand-authored codec. Older code's index cannot be assumed to identify the same value across releases. A later successful parse does not certify effective rules.

## V3.4 sandbox option identifier and primitive default catalogue

165 observed entries in the independent V3.4.0 client metadata reference. Reordered by source category only; internal ID is distinct from page order; defaults are primitive values, not user-facing labels. Values are selected from **ordered, discrete** sets; no interpolation or arbitrary continuous sliders. Not a current V3.5 or complete server effectiveness claim. Other options may be client presentation, and mod-defined locks may prevent changes. No game UI or assets are reproduced.

| Category | Internal ID | Enum identifier | Primitive default | Ordered value set |
|---|---:|---|---|---|
| General | 0 | `RangedDamage` | `1` | `DamageValues` |
| General | 1 | `MeleeDamage` | `1` | `DamageValues` |
| General | 2 | `BlockDamage` | `1` | `DamageValues` |
| General | 3 | `TerrainDamage` | `1` | `DamageValues` |
| General | 4 | `HeadshotMultiplier` | `1` | `DamageValues` |
| General | 17 | `IncomingDamage` | `1` | `DamageValues` |
| General | 6 | `WalkSpeed` | `1` | `PlayerSpeedValuesWithNone` |
| General | 7 | `RunSpeed` | `1` | `PlayerSpeedValues` |
| General | 5 | `CrouchSpeed` | `1` | `PlayerSpeedValues` |
| General | 112 | `CrouchRunSpeed` | `1` | `PlayerSpeedValues` |
| General | 8 | `JumpStrength` | `1` | `JumpStrength` |
| General | 10 | `StaminaRegen` | `1` | `StaminaRegen` |
| General | 9 | `StaminaUsage` | `1` | `StaminaUsage` |
| General | 18 | `XPMultiplier` | `1` | `XPGain` |
| General | 19 | `ShowXP` | `0` | `ShowXP` |
| General | 11 | `PlayerLevelBonusApplied` | `1` | `YesNo` |
| General | 116 | `SkillGainRate` | `1` | `SkillGainRate` |
| General | 117 | `SkillPointsPerLevel` | `1` | `PointsPer` |
| General | 15 | `NewbieCoat` | `1` | `YesNo` |
| General | 26 | `DeathPenalty` | `1` | `DeathPenalty` |
| General | 22 | `LoseItemsOnDeathType` | `0` | `LoseItemsOnDeathType` |
| General | 23 | `LoseItemsOnDeathCount` | `1` | `LoseItemCount` |
| General | 24 | `DegradeItemsOnDeath` | `0` | `DegradeItemsOnDeath` |
| General | 25 | `DegradeAmountOnDeath` | `0.1` | `MaxDegradationAmounts` |
| General | 27 | `DropOnDeath` | `1` | `DropOnDeath` |
| General | 28 | `DropOnQuit` | `0` | `DropOnQuit` |
| General | 161 | `HungerMultiplier` | `1` | `StaminaUsage` |
| General | 162 | `ThirstMultiplier` | `1` | `StaminaUsage` |
| General | 160 | `InfectionChance` | `1` | `SpeedValues` |
| General | 29 | `InfectionRate` | `1` | `SpeedValues` |
| General | 163 | `StackSizeMultiplier` | `1` | `MaxStackSize` |
| General | 20 | `EncumbranceModifier` | `1` | `Encumbrance` |
| General | 12 | `JarRefund` | `0.6` | `JarRefund` |
| Entities | 30 | `EnemySpawnMode` | `1` | `YesNo` |
| Entities | 43 | `MaxEnemyTier` | `5` | `MaxEnemyType` |
| Entities | 46 | `BiomeDayEnemyDensity` | `0` | `BiomeEnemyDensity` |
| Entities | 44 | `BiomeDayZombieRespawn` | `0` | `SlowToFast` |
| Entities | 155 | `BiomeDayAnimalDensity` | `0` | `BiomeEnemyDensity` |
| Entities | 45 | `BiomeDayAnimalRespawn` | `0` | `SlowToFast` |
| Entities | 158 | `BiomeNightEnemyDensity` | `0` | `BiomeEnemyDensity` |
| Entities | 156 | `BiomeNightZombieRespawn` | `0` | `SlowToFast` |
| Entities | 159 | `BiomeNightAnimalDensity` | `0` | `BiomeEnemyDensity` |
| Entities | 157 | `BiomeNightAnimalRespawn` | `0` | `SlowToFast` |
| Entities | 31 | `EntityDamage` | `1` | `DamageValues` |
| Entities | 42 | `EntityIncomingDamage` | `1` | `DamageValuesNoNone` |
| Entities | 32 | `BlockDamageAI` | `1` | `DamageValues` |
| Entities | 33 | `BlockDamageAIBM` | `1` | `DamageValues` |
| Entities | 16 | `HeadshotMode` | `0` | `HeadshotMode` |
| Entities | 13 | `ShowHealthBars` | `0` | `YesNo` |
| Entities | 14 | `ShowEnemyDamage` | `0` | `YesNo` |
| Entities | 34 | `ZombieMove` | `0` | `ZombieSpeeds` |
| Entities | 35 | `ZombieMoveNight` | `3` | `ZombieSpeeds` |
| Entities | 36 | `ZombieFeralMove` | `3` | `ZombieSpeeds` |
| Entities | 37 | `ZombieBMMove` | `3` | `ZombieSpeeds` |
| Entities | 38 | `ZombieFeralSense` | `0` | `ZombieFeralSense` |
| Entities | 39 | `AISmellMode` | `3` | `AISmellMode` |
| Entities | 41 | `ZombieRageChance` | `0.15` | `ZombieRageChance` |
| Entities | 40 | `AllowZombieDigging` | `1` | `YesNo` |
| Entities | 47 | `ZombiesEatAnimals` | `1` | `YesNo` |
| World | 60 | `GlobalGSModifier` | `1` | `LowDefaultHigh` |
| World | 61 | `BiomeGSModifier` | `1` | `LowDefaultHigh` |
| World | 55 | `BiomeProgression` | `1` | `YesNo` |
| World | 56 | `TemperatureSurvival` | `1` | `YesNo` |
| World | 74 | `MaxTechType` | `4` | `MaxTechType` |
| World | 73 | `WorkstationsInTheWild` | `0` | `JarRefund` |
| World | 48 | `BloodMoonFrequency` | `7` | `BloodMoonFrequency` |
| World | 49 | `BloodMoonRange` | `0` | `BloodMoonRange` |
| World | 51 | `BloodMoonEnemyCount` | `8` | `BloodMoonCount` |
| World | 50 | `BloodMoonWarning` | `1` | `BloodMoonWarning` |
| World | 52 | `AirDropFrequency` | `3` | `AirDrops` |
| World | 54 | `AirDropRandomTime` | `0` | `AirDropRandomTime` |
| World | 57 | `StormFreq` | `1` | `StormFrequency` |
| World | 58 | `StormWarning` | `1` | `YesNo` |
| World | 59 | `HeatMapSensitivity` | `1` | `DisabledLowDefaultHigh` |
| World | 66 | `DayNightLength` | `60` | `DayNightLength` |
| World | 67 | `DayLightLength` | `18` | `DayLightLength` |
| World | 53 | `AirDropMarker` | `1` | `YesNo` |
| World | 68 | `AllowMap` | `1` | `YesNo` |
| World | 69 | `AllowCompass` | `1` | `YesNo` |
| World | 70 | `AllowScreenMarkers` | `1` | `YesNo` |
| World | 71 | `ShowLocationInfo` | `1` | `ShowLocationTypes` |
| World | 72 | `ShowDayTime` | `1` | `YesNo` |
| Resources | 77 | `LootMaxTier` | `-1` | `ItemTierOptions` |
| Resources | 62 | `GlobalLSModifier` | `1` | `LowDefaultHigh` |
| Resources | 63 | `BiomeLSModifier` | `1` | `LowDefaultHigh` |
| Resources | 64 | `POITierLSModifier` | `1` | `LowDefaultHigh` |
| Resources | 75 | `LootRespawnDays` | `7` | `LootRespawnDays` |
| Resources | 76 | `LootTimer` | `1` | `SpeedValues` |
| Resources | 90 | `LootBagChance` | `1` | `LootAbundanceValues` |
| Resources | 78 | `GlobalLootCount` | `1` | `LootAbundanceValues` |
| Resources | 79 | `FoodLootCount` | `1` | `LootAbundanceValues` |
| Resources | 80 | `DrinkLootCount` | `1` | `LootAbundanceValues` |
| Resources | 81 | `MedicalLootCount` | `1` | `LootAbundanceValues` |
| Resources | 82 | `AmmoLootCount` | `1` | `LootAbundanceValues` |
| Resources | 83 | `ResourceLootCount` | `1` | `LootAbundanceValues` |
| Resources | 84 | `ArmorLootCount` | `1` | `LootAbundanceValues` |
| Resources | 85 | `MeleeLootCount` | `1` | `LootAbundanceValues` |
| Resources | 86 | `RangedLootCount` | `1` | `LootAbundanceValues` |
| Resources | 87 | `DukesLootCount` | `1` | `LootAbundanceValues` |
| Resources | 88 | `CraftingMagazinesLootCount` | `1` | `LootAbundanceValues` |
| Resources | 111 | `BookLootCount` | `1` | `LootAbundanceValues` |
| Resources | 89 | `TreasureMapChance` | `1` | `PlayerSpeedValues` |
| Resources | 101 | `MiningOutput` | `1` | `LootAbundanceValues` |
| Resources | 91 | `CropOutput` | `1` | `LootAbundanceValues` |
| Resources | 92 | `SeedDropOutput` | `1` | `LootAbundanceValues` |
| Resources | 102 | `HarvestingOutput` | `1` | `LootAbundanceValues` |
| Resources | 93 | `CropGrowthSpeed` | `1` | `CropGrowthSpeed` |
| Crafting | 96 | `CraftingProgression` | `1` | `YesNo` |
| Crafting | 100 | `CraftingMaxTier` | `-1` | `ItemTierOptions` |
| Crafting | 115 | `PointsPerMagazine` | `1` | `PointsPer` |
| Crafting | 94 | `BackpackCrafting` | `1` | `BackpackCrafting` |
| Crafting | 95 | `WorkstationCrafting` | `1` | `YesNo` |
| Crafting | 104 | `SmeltingType` | `0` | `SmeltingType` |
| Crafting | 97 | `CraftingTime` | `1` | `SpeedValues` |
| Crafting | 98 | `CraftingInput` | `1` | `SpeedValues` |
| Crafting | 99 | `CraftingOutput` | `1` | `StaminaRegen` |
| Crafting | 103 | `ScrappingOutput` | `1` | `SpeedValues` |
| Crafting | 105 | `DewCollectorTime` | `1` | `SpeedValues` |
| Crafting | 106 | `DewCollectorOutput` | `1` | `CollectorOutput` |
| Crafting | 107 | `DewCollectorInput` | `1` | `DewCollectorInput` |
| Crafting | 108 | `ApiaryTime` | `1` | `SpeedValues` |
| Crafting | 109 | `ApiaryOutput` | `1` | `CollectorOutput` |
| Crafting | 110 | `ApiaryInput` | `1` | `ApiaryInput` |
| Crafting | 152 | `ChickenCoopTime` | `1` | `SpeedValues` |
| Crafting | 153 | `ChickenCoopOutput` | `1` | `CollectorOutput` |
| Crafting | 154 | `ChickenCoopInput` | `1` | `ApiaryInput` |
| Crafting | 164 | `FullChickenStressEvent` | `1` | `FullChickenStressEvent` |
| Crafting | 21 | `ItemDegradation` | `1` | `DisabledLowDefaultHigh` |
| Crafting | 113 | `RepairTypes` | `3` | `RepairTypes` |
| Crafting | 114 | `MaxDegradationAmount` | `0` | `MaxDegradationAmounts` |
| Traders | 128 | `TradersEnabled` | `1` | `YesNo` |
| Traders | 129 | `VendingEnabled` | `1` | `YesNo` |
| Traders | 127 | `TraderHours` | `0` | `TraderHourPresets` |
| Traders | 132 | `TraderProtection` | `0` | `TraderArea` |
| Traders | 126 | `TraderDialog` | `1` | `YesNo` |
| Traders | 65 | `GlobalTSModifier` | `1` | `LowDefaultHigh` |
| Traders | 136 | `TraderMaxTier` | `-1` | `ItemTierOptions` |
| Traders | 134 | `TraderItemAbundance` | `1` | `LowDefaultHigh` |
| Traders | 138 | `VendingItemAbundance` | `1` | `LowDefaultHigh` |
| Traders | 133 | `TraderResetInterval` | `-1` | `TraderResetInterval` |
| Traders | 137 | `VendingResetInterval` | `-1` | `TraderResetInterval` |
| Traders | 130 | `TraderSellPrices` | `1` | `BarterValues` |
| Traders | 131 | `TraderBuyPrices` | `1` | `BarterValues` |
| Traders | 135 | `TraderBuyLimit` | `3` | `StarterSkillPoints` |
| Tasks | 139 | `ChallengesEnabled` | `1` | `YesNo` |
| Tasks | 118 | `QuestsEnabled` | `1` | `YesNo` |
| Tasks | 140 | `IntroChallengesEnabled` | `1` | `YesNo` |
| Tasks | 119 | `IntroQuestEnabled` | `1` | `YesNo` |
| Tasks | 120 | `TraderToTraderQuestsEnabled` | `1` | `YesNo` |
| Tasks | 124 | `BuriedQuestsEnabled` | `1` | `YesNo` |
| Tasks | 125 | `POIQuestsEnabled` | `1` | `YesNo` |
| Tasks | 122 | `QuestsPerTier` | `10` | `QuestPerTier` |
| Tasks | 123 | `QuestProgressionDailyLimit` | `4` | `QuestPerDay` |
| Tasks | 121 | `StarterSkillPoints` | `4` | `StarterSkillPoints` |
| Misc | 141 | `VehicleFuelUsage` | `1` | `DamageValues` |
| Misc | 142 | `VehicleEntityDamage` | `1` | `DamageValues` |
| Misc | 143 | `VehicleBlockDamage` | `1` | `DamageValues` |
| Misc | 144 | `VehicleSelfDamage` | `1` | `DamageValues` |
| Misc | 145 | `ElectricalOutput` | `1` | `StaminaRegen` |
| Misc | 146 | `SillyCelebrate` | `0` | `Celebrate` |
| Misc | 147 | `SillyBigHeads` | `0` | `YesNo` |
| Misc | 148 | `SillyTinyZombies` | `0` | `YesNo` |
| Misc | 150 | `SillyLowGravity` | `1` | `Gravity` |
| Misc | 149 | `SillySounds` | `0` | `YesNo` |
| Misc | 151 | `SillyBlackandWhite` | `0` | `YesNo` |

### Value set membership metadata (V3.4)

The 65 sets below preserve order because the serialized index depends on it. Numeric values, bool and enums require correct interpretation; use live labels and units, not inferred text. Revalidate all sets on installed build before codec design. 

| Value set identifier | Primitive type | Ordered observed values |
|---|---|---|
| `DamageValues` | float | 0, 0.25, 0.35, 0.5, 0.65, 0.75, 0.85, 1, 1.25, 1.5, 2, 2.5, 3 |
| `DamageValuesNoNone` | float | 0.25, 0.35, 0.5, 0.65, 0.75, 0.85, 1, 1.25, 1.5, 2, 2.5, 3 |
| `PlayerSpeedValues` | float | 0, 0.25, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 2, 3 |
| `PlayerSpeedValuesWithNone` | float | 0.25, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.2, 1.3, 1.4, 1.5, 2, 3 |
| `SpeedValues` | float | 0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 3 |
| `StaminaUsage` | float | 0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2 |
| `LootAbundanceValues` | float | 0, 0.25, 0.35, 0.5, 0.65, 0.75, 0.85, 1, 1.25, 1.5, 2, 3, 4, 5 |
| `ZombieRageChance` | float | 0, 0.15, 0.3, 0.35, 0.4, 0.5, 0.6, 0.75, 0.9, 1 |
| `ZombieSpeeds` | int | 0, 1, 2, 3, 4 |
| `AISmellMode` | int | 0, 1, 2, 3, 4, 5 |
| `JumpStrength` | float | 0, 0.5, 1, 1.25, 1.5, 2, 3 |
| `StaminaRegen` | float | 0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 3 |
| `XPGain` | float | 0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2, 3, 5 |
| `JarRefund` | float | 0, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1 |
| `BarterValues` | float | 0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2, 3, 4 |
| `DisabledLowDefaultHigh` | float | 0, 0.25, 0.5, 1, 1.5, 2 |
| `LowDefaultHigh` | float | 0.25, 0.5, 1, 1.5, 2 |
| `Encumbrance` | float | 10, 1.35, 1, 0.7, 0.35, 0 |
| `SkillGainRate` | int | 1, 2, 3, 4, 5 |
| `PointsPer` | int | 0, 1, 2, 3, 4, 5, 6, 7 |
| `StarterSkillPoints` | int | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 |
| `BloodMoonFrequency` | int | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 14, 20, 30 |
| `BloodMoonRange` | int | 0, 1, 2, 3, 4, 7, 10, 14, 20 |
| `BloodMoonWarning` | int | 0, 1, 2 |
| `BloodMoonCount` | int | 4, 6, 8, 10, 12, 16, 24, 32, 64 |
| `AirDrops` | int | 0, 1, 2, 3, 4, 5, 6 |
| `AirDropRandomTime` | int | 0, 1, 2, 3, 4, 5, 6 |
| `StormFrequency` | float | 0, 0.5, 1, 1.5, 2, 3, 4, 5 |
| `QuestPerTier` | int | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 |
| `QuestPerDay` | int | -1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 |
| `TraderArea` | int | 0, 1, 2 |
| `TraderResetInterval` | int | -1, 1, 2, 3, 4, 5, 6, 7, 14 |
| `ItemTierOptions` | int | -1, 1, 2, 3, 4, 5, 6 |
| `DewCollectorInput` | float | 0, 1, 2, 3 |
| `ApiaryInput` | float | 0, 0.2, 0.4, 0.6, 0.8, 1, 1.5, 2, 3 |
| `CollectorOutput` | float | 1, 2, 3, 4, 5 |
| `BackpackCrafting` | int | 0, 1, 2, 3 |
| `DeathPenalty` | int | 0, 1, 2, 3 |
| `DropOnDeath` | int | 0, 1, 2, 3, 4, 5, 6 |
| `DropOnQuit` | int | 0, 1, 2, 3, 4, 5 |
| `LoseItemsOnDeathType` | int | 0, 1, 2, 3, 4, 5 |
| `DegradeItemsOnDeath` | int | 0, 1, 2, 3 |
| `TraderHourPresets` | int | 0, 1, 2, 3, 4, 5, 6 |
| `YesNo` | bool | false, true |
| `Celebrate` | int | 0, 1, 2 |
| `ShowXP` | int | 0, 1, 2, 3 |
| `HeadshotMode` | int | 0, 1, 2 |
| `MaxEnemyType` | int | 0, 1, 2, 3, 4, 5 |
| `MaxTechType` | int | 0, 1, 2, 3, 4 |
| `LoseItemCount` | int | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 |
| `DayNightLength` | int | 10, 20, 30, 40, 50, 60, 90, 120 |
| `DayLightLength` | int | 0, 4, 6, 8, 10, 12, 14, 16, 18, 20, 24 |
| `LootRespawnDays` | int | -1, 5, 7, 10, 15, 20, 30, 40, 50 |
| `MaxChunkAge` | int | -1, 1, 3, 5, 7, 10, 20, 30, 40, 50, 75, 100 |
| `Gravity` | float | 0.5, 0.6, 0.7, 0.8, 0.9, 1 |
| `SlowToFast` | int | 0, 1, 2, 3, 4, 5 |
| `BiomeEnemyDensity` | int | -1, 0, 1, 2, 3, 4, 5 |
| `SmeltingType` | bool | false, true |
| `RepairTypes` | int | 0, 1, 2, 3 |
| `MaxDegradationAmounts` | float | 0, 0.05, 0.1, 0.15, 0.2, 0.25 |
| `CropGrowthSpeed` | float | 1000, 0, 0.2, 0.5, 0.75, 1, 1.5, 2, 3 |
| `ZombieFeralSense` | int | 0, 1, 2, 3 |
| `FullChickenStressEvent` | int | 0, 1, 2, 3, 4, 5 |
| `ShowLocationTypes` | int | 0, 1, 2 |
| `MaxStackSize` | float | 0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4, 5 |

`sandbox_overrides.xml` (Data/Config) can define presets by `name`, `description`, `code`, `default`, and declare option locks with `sandbox_override` and `option`. Use compatible authorized modlets instead of altering vendor files; verify which locks apply to server and clients. Community suggests format version header plus compact option/value-index records (source pinned above); do not implement based on this alone. Official V3.1 warning makes rejection/verification more important than codec success. `getsandboxoptions` / `gso` (reported `true` for all settings) and generated API metadata are preferred evidence for effective rules. 

## V3.4 command registry identifiers

194 rows from pinned community class inventory: 190 unique command classes, 4 alias rows in this particular source. Blank documented permission is represented by —, not a claim of unrestricted access; source describes inherited/default behavior. Many entries are client-only, diagnostics, game/content authoring or destructive. Presence in an assembly does not establish server availability, usage, authorization, remote effect or safety. Only validate safe read-only discovery first. Console/Telnet/stdin and WebAPI/in-game commands have distinct authorization paths; authenticated raw Telnet and local stdin should be considered privileged, not scoped to in-game command permissions. Individual command execution must record context, target, authority, response, actual effect, persistence and exit status. No arbitrary command relay for general users.

| Registry name | Class identifier (distinct aliases noted) | Explicit default permission in source |
|---|---|---|
| `AccDecay` | `ConsoleCmdAccDecay` | — |
| `admin` | `ConsoleCmdAdmin` | — |
| `AdminSpeed` | `AdminSpeedConsoleCmd` | — |
| `agemap` | `ConsoleCmdSaveChunkAgeMap` | — |
| `ai` | `ConsoleCmdAI` | — |
| `aiddebug` | `ConsoleCmdAIDirectorDebug` | — |
| `as` | `AdminSpeedConsoleCmd` (alias) | — |
| `audio` | `ConsoleCmdAudioManager` | — |
| `automation` | `ConsoleCmdAutomation` | 1000 |
| `automove` | `ConsoleCmdAutoMove` | — |
| `ban` | `ConsoleCmdBan` | — |
| `bents` | `ConsoleCmdBents` | — |
| `buff` | `ConsoleCmdBuff` | — |
| `buffplayer` | `ConsoleCmdBuffPlayer` | — |
| `camera` | `ConsoleCmdCamera` | — |
| `ccphysics` | `ConsoleCmdCCPhysics` | 1000 |
| `challenges` | `ConsoleCmdChallenges` | — |
| `chunkcache` | `ConsoleCmdChunkCache` | 1000 |
| `chunkobserver` | `ConsoleCmdPlaceObserver` | — |
| `chunkreset` | `ConsoleCmdChunkReset` | — |
| `commandpermission` | `ConsoleCmdCommandPermissions` | — |
| `config` | `ConsoleCmdConfig` | — |
| `createwebuser` | `ConsoleCmdCreateWebUser` | 1000 |
| `creativemenu` | `ConsoleCmdCreativeMenu` | — |
| `cvar` | `ConsoleCmdCVar` | — |
| `damagereset` | `ConsoleCmdDamageReset` | — |
| `debuff` | `ConsoleCmdDebuff` | — |
| `debuffplayer` | `ConsoleCmdDebuffPlayer` | — |
| `debuggamestats` | `ConsoleCmdDebugGameStats` | — |
| `debugjiggle` | `ConsoleCmdDebugJiggle` | — |
| `debugmenu` | `ConsoleCmdDebugMenu` | — |
| `debugpanels` | `ConsoleCmdDebugPanels` | — |
| `debugshot` | `ConsoleCmdDebugShot` | 1000 |
| `debugweather` | `ConsoleCmdDebugWeather` | 1000 |
| `decomgr` | `ConsoleCmdDecoMgr` | 1000 |
| `discord` | `ConsoleCmdDiscord` | — |
| `dms` | `ConsoleCmdDMS` | — |
| `Dynamic mesh` | `DynamicMeshConsoleCmd` | — |
| `Dynamic mesh debug` | `DynamicMeshDebugConsoleCmd` | — |
| `dynamicproperties` | `ConsoleCmdDynamicProperties` | — |
| `enablerendering` | `EnableRendering` | — |
| `exhausted` | `ConsoleCmdExhausted` | — |
| `expiryinfo` | `ConsoleCmdPrintChunkExpiryInfo` | — |
| `exportcurrentconfigs` | `ConsoleCmdExportCurrentConfigs` | 1000 |
| `exportprefab` | `ConsoleCmdExportPrefab` | — |
| `fallingblocks` | `ConsoleCmdFallingBlocks` | 1000 |
| `floatingorigin` | `ConsoleCmdFloatingOrigin` | — |
| `ForceEventDate` | `ConsoleCmdForceEventDate` | — |
| `fov` | `ConsoleCmdFov` | — |
| `ftw` | `ConsoleCmdLogFellThroughWorldDebugInfo` | — |
| `gamestage` | `ConsoleCmdGameStage` | — |
| `getgamepref` | `ConsoleCmdGetGamePrefs` | 1000 |
| `getgamestat` | `ConsoleCmdGetGameStats` | 1000 |
| `getlogpath` | `ConsoleCmdGetLogfilePath` | 1000 |
| `getoptions` | `ConsoleCmdGetOptions` | 1000 |
| `getsandboxoptions` | `ConsoleCmdGetSandboxOptions` | 1000 |
| `gettime` | `ConsoleCmdGetTime` | 1000 |
| `gfx` | `ConsoleCmdGfx` | 1000 |
| `give` | `ConsoleCmdGive` | — |
| `givequest` | `ConsoleCmdGiveQuest` | — |
| `giveself` | `ConsoleCmdGiveQualityItem` | — |
| `giveselfxp` | `ConsoleCmdSelfExp` | — |
| `givexp` | `ConsoleCmdGiveXp` | — |
| `graph` | `ConsoleCmdGraph` | 1000 |
| `help` | `ConsoleCmdHelp` | 1000 |
| `invalidatecaches` | `InvalidateCachesCmd` | — |
| `jds` | `ConsoleCmdServerJunkDrone` | — |
| `junkDrone` | `ConsoleCmdJunkDrone` | — |
| `kick` | `ConsoleCmdKick` | — |
| `kickall` | `ConsoleCmdKickAll` | — |
| `kill` | `ConsoleCmdKill` | — |
| `killall` | `ConsoleCmdKillAll` | — |
| `lgo` | `ConsoleCmdListGameObjects` | — |
| `lights` | `ConsoleCmdLights` | — |
| `listdlc` | `ConsoleCmdListDLC` | — |
| `li` | `ConsoleCmdListItems` (alias) | — |
| `listents` | `ConsoleCmdListEntities` | — |
| `listitems` | `ConsoleCmdListItems` | — |
| `listplayerids` | `ConsoleCmdListPlayerIds` | 1000 |
| `listplayers` | `ConsoleCmdListPlayers` | — |
| `listthreads` | `ConsoleCmdListThreads` | 1000 |
| `logenv` | `ConsoleCmdLogEnvironment` | — |
| `loggamestate` | `ConsoleCmdLogGameState` | — |
| `loglevel` | `ConsoleCmdLogLevel` | — |
| `loot` | `ConsoleCmdLoot` | 1000 |
| `mapdata` | `ConsoleCmdMapData` | — |
| `mem` | `ConsoleCmdMem` | — |
| `memcl` | `ConsoleCmdMemCl` | 1000 |
| `memprofile` | `ConsoleCmdMemoryProfiler` | — |
| `meshdatamanager` | `ConsoleCmdMeshDataManager` | 1000 |
| `mumblepositionalaudio` | `ConsoleCmdMumblePositionalAudio` | — |
| `na` | `ConsoleCmdNewAvatarTest` | — |
| `networkclient` | `ConsoleCmdNetworkClient` | — |
| `networkserver` | `ConsoleCmdNetworkServer` | — |
| `newweathersurvival` | `ConsoleCmdNewWeatherSurvival` | — |
| `occlusion` | `ConsoleCmdOcclusion` | — |
| `openiddebug` | `EnableOpenIDDebug` | — |
| `overlap` | `ConsoleCmdOverlapRecovery` | — |
| `overridemaxplayercount` | `ConsoleCmdOverrideServerMaxPlayerCount` | — |
| `pathtest` | `ConsoleCmdPathTest` | — |
| `performanceprofiler` | `ConsoleCmdPerformanceProfiler` | 1000 |
| `permissionsallowed` | `ConsoleCmdPermissionsAllowed` | — |
| `pirs` | `ConsoleCmdPIRS` | — |
| `placeblockrotations` | `ConsoleCmdPlaceBlockRotations` | — |
| `placeblockshapes` | `ConsoleCmdPlaceBlockShapes` | — |
| `playerOwnedEntities` | `ConsoleCmdLogOwnedEntities` | — |
| `playervisitmap` | `ConsoleCmdPlayerVisitMap` | — |
| `pois` | `ConsoleCmdPois` | — |
| `poiwaypoints` | `ConsoleCmdPOIWaypoints` | — |
| `pplist` | `ConsoleCmdPPList` | — |
| `prefab` | `ConsoleCmdPrefab` | — |
| `prefabeditor` | `ConsoleCmdPrefabEditor` | — |
| `prefabupdater` | `ConsoleCmdPrefabUpdater` | — |
| `profilenetwork` | `ConsoleCmdProfileNetwork` | — |
| `profiler` | `ConsoleCmdProfiler` | — |
| `profiling` | `ConsoleCmdProfiling` | — |
| `regionreset` | `ConsoleCmdRegionReset` | — |
| `reloadentityclasses` | `ConsoleCmdReloadEntityClasses` | — |
| `removequest` | `ConsoleCmdRemoveQuest` | — |
| `rendermap` | `RenderMap` | — |
| `repairchunkdensity` | `ConsoleCmdRepairChunkDensity` | — |
| `resetallstats` | `ConsoleCmdResetAchievementStats` | — |
| `saveworld` | `ConsoleCmdSaveWorld` | — |
| `say` | `ConsoleCmdServerMessage` | — |
| `ScreenEffect` | `ConsoleCmdScreenEffect` | — |
| `sdcs` | `ConsoleCmdSDCS` | — |
| `sdminfo` | `ConsoleCmdSaveDataManagerInfo` | — |
| `setgamepref` | `ConsoleCmdSetGamePref` | — |
| `setgamestat` | `ConsoleCmdSetGameStat` | — |
| `settargetfps` | `ConsoleCmdSetTargetFps` | — |
| `settempunit` | `ConsoleCmdSetTempUnit` | 1000 |
| `settime` | `ConsoleCmdSetTime` | — |
| `setwatervalue` | `ConsoleCmdSetWaterValue` | — |
| `show` | `ConsoleCmdShow` | — |
| `showalbedo` | `ConsoleCmdShowAlbedo` | — |
| `showchunkdata` | `ConsoleCmdShowChunkData` | — |
| `showClouds` | `ConsoleCmdShowClouds` | — |
| `showhits` | `ConsoleCmdShowHits` | — |
| `shownexthordetime` | `ConsoleCmdAIDirectorShowNextWanderingHordeTime` | — |
| `shownormals` | `ConsoleCmdShowNormals` | — |
| `showspecular` | `ConsoleCmdShowSpecular` | — |
| `showswings` | `ConsoleCmdShowSwings` | — |
| `showtriggers` | `ConsoleCmdShowTriggers` | — |
| `shutdown` | `ConsoleCmdShutdown` | — |
| `signeditordebug` | `ConsoleCmdSignEditorDebug` | 1000 |
| `signtexman` | `ConsoleCmdSignTextureManager` | 1000 |
| `sleep` | `ConsoleCmdSleep` | — |
| `sleeper` | `ConsoleCmdSleeper` | — |
| `smoothpoi` | `ConsoleCmdSmoothPOI` | — |
| `smoothworldall` | `ConsoleCmdSmoothWorldAll` | — |
| `spawnairdrop` | `ConsoleCmdAIDirectorSpawnAirDrop` | — |
| `spawnentity` | `ConsoleCmdSpawnEntity` | — |
| `spawnentityat` | `ConsoleCmdSpawnEntityAt` | — |
| `spawnscouts` | `ConsoleCmdAIDirectorSpawnScouts` | — |
| `SpawnScreen` | `ConsoleCmdSpawnScreen` | — |
| `spawnsupplycrate` | `ConsoleCmdAIDirectorSpawnSupplyCrate` | — |
| `spawnwandering` | `ConsoleCmdAIDirectorSpawnHorde` | — |
| `spectator` | `ConsoleCmdSpectatorMode` | — |
| `spectrum` | `ConsoleCmdSpectrum` | — |
| `squarespiral` | `ConsoleCmdSquareSpiral` | — |
| `stab` | `ConsoleCmdStab` | — |
| `starve` | `ConsoleCmdStarve` | — |
| `switchview` | `ConsoleCmdSwitchView` | — |
| `SystemInfo` | `ConsoleCmdSystemInfo` | — |
| `teleport` | `ConsoleCmdTeleport` | — |
| `teleportplayer` | `ConsoleCmdTeleportPlayer` | — |
| `teleportpoirelative` | `ConsoleCmdTeleportPoiRelative` | — |
| `testCensor` | `ConsoleCmdCensor` | — |
| `testDismemberment` | `ConsoleCmdDismemberment` | — |
| `testloop` | `ConsoleCmdTestLoop` | — |
| `testoccreport` | `ConsoleCmdBugReportOcclusionManager` | — |
| `thirsty` | `ConsoleCmdThirsty` | — |
| `tppoi` | `ConsoleCmdTeleportPoi` | — |
| `traderarea` | `ConsoleCmdTraderArea` | — |
| `transformdebug` | `ConsoleCmdTransformDebug` | — |
| `trees` | `ConsoleCmdTrees` | — |
| `twitch` | `ConsoleCmdTwitchCommand` | — |
| `twitchadmin` | `ConsoleCmdTwitchAdminCommand` | — |
| `uioptions` | `ConsoleCmdUIOptions` | 1000 |
| `unlock` | `ConsoleCommandUnlockInventories` | — |
| `version` | `ConsoleCmdVersion` | — |
| `versionui` | `ConsoleCmdVersionUi` | — |
| `visitmap` | `ConsoleCmdVisitMap` | — |
| `vpois` | `ConsoleCmdVisitPois` | — |
| `weather` | `ConsoleCmdWeather` | — |
| `weathersurvival` | `ConsoleCmdWeatherSurvival` | — |
| `webpermission` | `WebPermissionsCmd` | — |
| `webtokens` | `WebTokens` | — |
| `whitelist` | `ConsoleCmdWhitelist` | — |
| `worldchunkreset` | `ConsoleCmdWorldChunkReset` | — |
| `wsmats` | `ConsoleCmdWorkstationMaterials` | — |
| `xui` | `ConsoleCmdXui` | — |
| `zd` | `DynamicMeshDebugConsoleCmd` (alias) | — |
| `zz` | `DynamicMeshConsoleCmd` (alias) | — |

Priority operator workflows to verify: `help`, `version`, `listplayers`, `listplayerids`, `pplist`, `gettime`, `getsandboxoptions`, `getgamepref`, `getgamestat`, `saveworld`, `shutdown`, `say`, `kick`, `ban`, `whitelist`, `admin`, `commandpermission`, `webtokens`, `webpermission`, `createwebuser`, `loglevel`. World reset, chunk/region reset, timer changes, spawn or inventory mutations, debug privileges and extension-specific commands require separate explicit game-state authority and a recovery plan. Do not probe by executing them. Legacy and mods may introduce commands not in this extracted inventory; verify runtime `help` on a private disposable instance. 
- Numeric permission scale 0 (full admin) toward 1000 (regular account); command permission table and user/group roles distinct. One whitelist entry can exclude all unlisted players. Identity can be platform+user identifier instead of transient entity ID or ambiguous name. Read, grant, revoke, and re-read; preserve private file and honor authority boundaries.
- [Official port reference](https://support.7daystodie.com/hc/en-us/articles/48451426400916-Opening-Ports-in-Firewall) reports Telnet 8081 TCP raw socket and Dashboard 8080 TCP. No password means reported loopback-only Telnet, configured password is highly privileged remote channel; do not expose publicly or assume encryption. [Community console dispatch detail](https://github.com/hordeforge/7dtd-engine-research/blob/5f19e06abeae49129da4ba30b1efb932b56c4947/docs/admin/console-commands.md) confirms local/Telnet paths differ from in-game and HTTP permission gates.
- [Official V3.0 notes](https://support.7daystodie.com/hc/en-us/articles/50318172509972-V3-0-Dead-Hot-Summer-Release-Note) place WebDashboard inside core instead of a mod. [Community WebAPI docs](https://7d2dmodding.wiki.gg/wiki/WebAPI) report runtime-generated OpenAPI under dashboard URL with viewer /rapidoc.html and per-mod spec fragments. [Pinned webserver evidence](https://github.com/hordeforge/7dtd-engine-research/blob/5f19e06abeae49129da4ba30b1efb932b56c4947/docs/admin/webserver.md) is V3.2-era: ServerState (ServerStats, ServerInfo, GamePrefs, GameStats, SandboxSettings); WorldState (Player, Animal, Bloodmoon, Hostile); GameData (Item, Mods, EntityClass); Permissions (WebUsers, WebModules, WebApiTokens, UserPermissions, CommandPermissions, Whitelist, Blacklist, RegisterUser); Command, LogApi, OpenAPI. API group and class names are not authenticated endpoint paths/verbs. Verify live spec, methods, required privilege, token rotation, identity mappings, rate limits and TLS/private reachability. `SandboxSettings` lookup is important for discovering exact version-specific option metadata; not a verified write contract.
- SSE (community V3.3 source) delivers log events; verify auth, redaction, cursor/reconnection, gaps and stream limits; don't claim full typed gameplay event bus. Web modules, tokens, registration cookies and console command permissions are different; protect credentials and restrict anonymous data.

## XML static loading targets (V3.4)

50 observed identifiers; flags boot/startup, S2C/client synchronization, reload eligibility, clientFile/client file. The table isn't an exhaustive filesystem listing or approval to edit/reload. Some assets and DLLs require installation on clients. XPath patch order/mod version, persistence dependencies and anti-cheat profiles matter. Reload-eligible flag alone does not demonstrate safe live mutation.

| Loader name | Reported load flags |
|---|---|
| `events` | boot, S2C |
| `materials` | S2C |
| `physicsbodies` | S2C |
| `painting` | S2C |
| `shapes` | S2C, reload |
| `blocks` | S2C, reload |
| `progression` | S2C, reload |
| `buffs` | S2C, reload |
| `misc` | S2C, reload |
| `toolbelt` | S2C |
| `items` | S2C, reload |
| `item_modifiers` | S2C, reload |
| `entityclasses` | S2C |
| `qualityinfo` | S2C |
| `sounds` | S2C |
| `recipes` | S2C, reload |
| `blockplaceholders` | S2C |
| `loot` | S2C, reload |
| `entitygroups` | S2C |
| `utilityai` | S2C |
| `vehicles` | S2C, reload |
| `rwgmixer` | boot |
| `weathersurvival` | S2C |
| `archetypes` | boot, S2C, clientFile |
| `challenges` | S2C, reload |
| `quests` | S2C |
| `traders` | S2C, reload |
| `npc` | S2C |
| `dialogs` | S2C |
| `ui_display` | S2C, reload |
| `nav_objects` | S2C, reload |
| `gamestages` | - |
| `gameevents` | S2C, reload |
| `twitch` | S2C, reload |
| `twitch_events` | S2C, reload |
| `dmscontent` | S2C |
| `XUi_Common/styles` | S2C |
| `XUi_Common/templates` | S2C |
| `XUi_InGame/styles` | S2C |
| `XUi_InGame/templates` | S2C |
| `XUi_InGame/windows` | S2C |
| `XUi_InGame/xui` | S2C |
| `biomes` | S2C |
| `worldglobal` | S2C, reload |
| `spawning` | - |
| `loadingscreen` | boot, reload |
| `subtitles` | boot |
| `videos` | boot |
| `signs` | - |
| `sandbox_overrides` | boot, S2C |

## Internal enum reference — not an operator schema

Preserve identifiers and numeric indices as version-pinned navigation for potential read-only stat/pref mapping. These are 317 prefs and 82 stats rows including sentinel rows; no assumption all are exposed on the web, mutable, persisted or relevant to a server. Do not publish client config, secret values, player state or enum-based write access. The V3.5 live OpenAPI and command help must determine supported management fields independently.

| GamePrefs index | Identifier | GameStats index | Identifier |
|---:|---|---:|---|
| 0 | `CreateLevelName` | 0 | `GameState` |
| 1 | `CreateLevelDim` | 1 | `GameModeId` |
| 2 | `OptionsAmbientVolumeLevel` | 2 | `TimeLimitActive` |
| 3 | `OptionsMusicVolumeLevel` | 3 | `TimeLimitThisRound` |
| 4 | `OptionsMenuMusicVolumeLevel` | 4 | `DayLimitActive` |
| 5 | `OptionsOverallAudioVolumeLevel` | 5 | `DayLimitThisRound` |
| 6 | `OptionsGfxAASharpness` | 6 | `FragLimitActive` |
| 7 | `OptionsGfxWaterQuality` | 7 | `FragLimitThisRound` |
| 8 | `OptionsGfxViewDistance` | 8 | `ShowWindow` |
| 9 | `OptionsGfxShadowDistance` | 9 | `LoadScene` |
| 10 | `UNUSED_OptionsPlayerModel` | 10 | `CurrentRoundIx` |
| 11 | `OptionsPlayerModelTexture` | 11 | `TimeOfDayIncPerSec` |
| 12 | `OptionsGfxAA` | 12 | `EnemyCount` |
| 13 | `OptionsLookSensitivity` | 13 | `AnimalCount` |
| 14 | `OptionsZoomSensitivity` | 14 | `ShowAllPlayersOnMap` |
| 15 | `OptionsInvertMouse` | 15 | `ShowFriendPlayerOnMap` |
| 16 | `OptionsGfxFOV` | 16 | `ShowSpawnWindow` |
| 17 | `UNUSED_OptionsFieldOfViewNew` | 17 | `UNUSED_ShowZombieCounter` |
| 18 | `ServerPort` | 18 | `IsCreativeMenuEnabled` |
| 19 | `ServerIP` | 19 | `IsTeleportEnabled` |
| 20 | `ServerPassword` | 20 | `IsFlyingEnabled` |
| 21 | `ServerName` | 21 | `IsPlayerDamageEnabled` |
| 22 | `ServerDescription` | 22 | `IsPlayerCollisionEnabled` |
| 23 | `ServerWebsiteURL` | 23 | `PlayerKillingMode` |
| 24 | `ServerPasswordCache` | 24 | `IsSpawnEnemies` |
| 25 | `ServerIsPublic` | 25 | `IsSpawnNearOtherPlayer` |
| 26 | `ServerMaxPlayerCount` | 26 | `IsSaveSupplyCrates` |
| 27 | `ServerAllowCrossplay` | 27 | `IsResetMapOnRestart` |
| 28 | `ServerEACPeerToPeer` | 28 | `ScoreZombieKillMultiplier` |
| 29 | `GameMode` | 29 | `ScorePlayerKillMultiplier` |
| 30 | `GameDifficulty` | 30 | `ScoreDiedMultiplier` |
| 31 | `GameName` | 31 | `IsVersionCheckDone` |
| 32 | `GameNameClient` | 32 | `ZombieHordeMeter` |
| 33 | `GameWorld` | 33 | `DropOnDeath` |
| 34 | `GameVersion` | 34 | `DropOnQuit` |
| 35 | `ConnectToServerIP` | 35 | `DeathPenalty` |
| 36 | `ConnectToServerPort` | 36 | `LootTimer` |
| 37 | `PlayerName` | 37 | `GameDifficulty` |
| 38 | `UNUSED_PlayerId` | 38 | `UNUSED_GameDifficultyBonus` |
| 39 | `PlayerPassword` | 39 | `BloodMoonEnemyCount` |
| 40 | `PlayerAutologin` | 40 | `EnemySpawnMode` |
| 41 | `PlayerToken` | 41 | `EnemyDifficulty` |
| 42 | `PlayerSafeZoneHours` | 42 | `DayLightLength` |
| 43 | `PlayerSafeZoneLevel` | 43 | `LandClaimCount` |
| 44 | `DebugMenuShowTasks` | 44 | `LandClaimSize` |
| 45 | `DebugMenuEnabled` | 45 | `LandClaimDeadZone` |
| 46 | `DebugStopEnemiesMoving` | 46 | `LandClaimExpiryTime` |
| 47 | `CreativeMenuEnabled` | 47 | `LandClaimDecayMode` |
| 48 | `FavoriteServersList` | 48 | `LandClaimOnlineDurabilityModifier` |
| 49 | `UNUSED_ControlPanelPort` | 49 | `LandClaimOfflineDurabilityModifier` |
| 50 | `UNUSED_ControlPanelPassword` | 50 | `LandClaimOfflineDelay` |
| 51 | `DynamicSpawner` | 51 | `AirDropFrequency` |
| 52 | `PlayerKillingMode` | 52 | `GlobalMessageToShow` |
| 53 | `MatchLength` | 53 | `AirDropMarker` |
| 54 | `FragLimit` | 54 | `PartySharedKillRange` |
| 55 | `RebuildMap` | 55 | `ChunkStabilityEnabled` |
| 56 | `JoiningOptions` | 56 | `AutoParty` |
| 57 | `ZombiePlayers` | 57 | `OptionsPOICulling` |
| 58 | `BuildCreate` | 58 | `BloodMoonDay` |
| 59 | `DayCount` | 59 | `BlockDamagePlayer` |
| 60 | `DayNightLength` | 60 | `XPMultiplier` |
| 61 | `DayLightLength` | 61 | `BloodMoonWarning` |
| 62 | `BloodMoonFrequency` | 62 | `AllowedViewDistance` |
| 63 | `BloodMoonRange` | 63 | `BedrollExpiryTime` |
| 64 | `BloodMoonWarning` | 64 | `TwitchBloodMoonAllowed` |
| 65 | `ShowFriendPlayerOnMap` | 65 | `QuestProgressionDailyLimit` |
| 66 | `AdminFileName` | 66 | `BiomeProgression` |
| 67 | `UNUSED_ControlPanelEnabled` | 67 | `StormFreq` |
| 68 | `TelnetEnabled` | 68 | `CameraRestrictionMode` |
| 69 | `TelnetPort` | 69 | `JarRefund` |
| 70 | `ZombieFeralSense` | 70 | `SandboxPreset` |
| 71 | `UNUSED_OptionsSSAO` | 71 | `SandboxCode` |
| 72 | `ZombieMove` | 72 | `DayNightLength` |
| 73 | `ZombieMoveNight` | 73 | `BlockDamageAI` |
| 74 | `ZombieFeralMove` | 74 | `BlockDamageAIBM` |
| 75 | `ZombieBMMove` | 75 | `LootAbundance` |
| 76 | `OptionsGfxLODDistance` | 76 | `LootRespawnDays` |
| 77 | `DropOnDeath` | 77 | `GlobalGSModifier` |
| 78 | `DropOnQuit` | 78 | `BiomeGSModifier` |
| 79 | `DeathPenalty` | 79 | `GlobalLSModifier` |
| 80 | `LootTimer` | 80 | `BiomeLSModifier` |
| 81 | `BloodMoonEnemyCount` | 81 | `Last` |
| 82 | `EnemySpawnMode` | — | — |
| 83 | `EnemyDifficulty` | — | — |
| 84 | `BlockDamagePlayer` | — | — |
| 85 | `BlockDamageAI` | — | — |
| 86 | `BlockDamageAIBM` | — | — |
| 87 | `LootAbundance` | — | — |
| 88 | `LootRespawnDays` | — | — |
| 89 | `TelnetPassword` | — | — |
| 90 | `LandClaimCount` | — | — |
| 91 | `LandClaimSize` | — | — |
| 92 | `LandClaimDeadZone` | — | — |
| 93 | `LandClaimExpiryTime` | — | — |
| 94 | `LandClaimDecayMode` | — | — |
| 95 | `LandClaimOnlineDurabilityModifier` | — | — |
| 96 | `LandClaimOfflineDurabilityModifier` | — | — |
| 97 | `LandClaimOfflineDelay` | — | — |
| 98 | `AirDropFrequency` | — | — |
| 99 | `MaxSpawnedZombies` | — | — |
| 100 | `PartySharedKillRange` | — | — |
| 101 | `UNUSED_SaveGameFolder` | — | — |
| 102 | `OptionsMicVolumeLevel` | — | — |
| 103 | `OptionsVoiceVolumeLevel` | — | — |
| 104 | `OptionsVoiceChatEnabled` | — | — |
| 105 | `OptionsGfxTexQuality` | — | — |
| 106 | `AutopilotMode` | — | — |
| 107 | `SelectionOperationMode` | — | — |
| 108 | `SelectionContextMode` | — | — |
| 109 | `EACEnabled` | — | — |
| 110 | `PersistentPlayerProfiles` | — | — |
| 111 | `XPMultiplier` | — | — |
| 112 | `OptionsAudioOcclusion` | — | — |
| 113 | `LastGameResetRevision` | — | — |
| 114 | `OptionsGfxResolution` | — | — |
| 115 | `OptionsGfxVsync` | — | — |
| 116 | `OptionsGfxReflectQuality` | — | — |
| 117 | `OptionsGfxResetRevision` | — | — |
| 118 | `OptionsGfxSignQuality` | — | — |
| 119 | `UNUSED_OptionsReflectionCullList` | — | — |
| 120 | `UNUSED_OptionsReflectionFarClip` | — | — |
| 121 | `UNUSED_OptionsReflectionShadowDistance` | — | — |
| 122 | `UNUSED_OptionsReflectionBounces` | — | — |
| 123 | `UNUSED_OptionsReflectionTimeSlicingMode` | — | — |
| 124 | `UNUSED_OptionsReflectionRefreshMode` | — | — |
| 125 | `OptionsGfxObjQuality` | — | — |
| 126 | `OptionsGfxGrassDistance` | — | — |
| 127 | `UNUSED_OptionsMotionBlur` | — | — |
| 128 | `UNUSED_OptionsObjectBlur` | — | — |
| 129 | `MaxSpawnedAnimals` | — | — |
| 130 | `UNUSED_OptionsBloom` | — | — |
| 131 | `UNUSED_OptionsSunShafts` | — | — |
| 132 | `UNUSED_OptionsDOF` | — | — |
| 133 | `OptionsGfxReflectShadows` | — | — |
| 134 | `OptionsAllowController` | — | — |
| 135 | `OptionsGfxQualityPreset` | — | — |
| 136 | `OptionsScreenBoundsValue` | — | — |
| 137 | `OptionsInterfaceSensitivity` | — | — |
| 138 | `OptionsControllerVibration` | — | — |
| 139 | `NoGraphicsMode` | — | — |
| 140 | `OptionsHudSize` | — | — |
| 141 | `OptionsHudOpacity` | — | — |
| 142 | `OptionsShowCrosshair` | — | — |
| 143 | `OptionsShowCompass` | — | — |
| 144 | `ServerDisabledNetworkProtocols` | — | — |
| 145 | `OptionsBackgroundGlobalOpacity` | — | — |
| 146 | `OptionsForegroundGlobalOpacity` | — | — |
| 147 | `UNUSED_OptionsGamma` | — | — |
| 148 | `OptionsStabSpawnBlocksOnGround` | — | — |
| 149 | `OptionsTempCelsius` | — | — |
| 150 | `AirDropMarker` | — | — |
| 151 | `OptionsGfxWaterPtlLimiter` | — | — |
| 152 | `UNUSED_OptionsGfxUMATexQuality` | — | — |
| 153 | `HideCommandExecutionLog` | — | — |
| 154 | `MaxUncoveredMapChunksPerPlayer` | — | — |
| 155 | `ServerReservedSlots` | — | — |
| 156 | `ServerReservedSlotsPermission` | — | — |
| 157 | `ServerAdminSlots` | — | — |
| 158 | `ServerAdminSlotsPermission` | — | — |
| 159 | `GameGuidClient` | — | — |
| 160 | `BedrollDeadZoneSize` | — | — |
| 161 | `LastLoadedPrefab` | — | — |
| 162 | `UNUSED_LastLoadedPrefabSize` | — | — |
| 163 | `OptionsJournalPopup` | — | — |
| 164 | `OptionsFilterProfanity` | — | — |
| 165 | `TelnetFailedLoginLimit` | — | — |
| 166 | `TelnetFailedLoginsBlocktime` | — | — |
| 167 | `TerminalWindowEnabled` | — | — |
| 168 | `ServerEnabled` | — | — |
| 169 | `ServerVisibility` | — | — |
| 170 | `ServerLoginConfirmationText` | — | — |
| 171 | `WorldGenSeed` | — | — |
| 172 | `WorldGenSize` | — | — |
| 173 | `OptionsGfxTreeDistance` | — | — |
| 174 | `OptionsPOICulling` | — | — |
| 175 | `OptionsDynamicMusicEnabled` | — | — |
| 176 | `OptionsDynamicMusicDailyTime` | — | — |
| 177 | `OptionsPlayChanceFrequency` | — | — |
| 178 | `OptionsPlayChanceProbability` | — | — |
| 179 | `UNUSED_UserDataFolder` | — | — |
| 180 | `OptionsGfxStreamMipmaps` | — | — |
| 181 | `UNUSED_OptionsStreamingMipmapsBudget` | — | — |
| 182 | `OptionsGfxBloom` | — | — |
| 183 | `OptionsGfxDOF` | — | — |
| 184 | `OptionsGfxMotionBlur` | — | — |
| 185 | `OptionsGfxSSAO` | — | — |
| 186 | `OptionsGfxSSReflections` | — | — |
| 187 | `OptionsGfxSunShafts` | — | — |
| 188 | `OptionsDisableChunkLODs` | — | — |
| 189 | `ServerMaxWorldTransferSpeedKiBs` | — | — |
| 190 | `ServerMaxAllowedViewDistance` | — | — |
| 191 | `OptionsGfxOcclusion` | — | — |
| 192 | `BedrollExpiryTime` | — | — |
| 193 | `OptionsGfxTexFilter` | — | — |
| 194 | `OptionsGfxTerrainQuality` | — | — |
| 195 | `OptionsGfxBrightness` | — | — |
| 196 | `LastLoadingTipRead` | — | — |
| 197 | `OptionsGfxDynamicMode` | — | — |
| 198 | `OptionsGfxDynamicMinFPS` | — | — |
| 199 | `OptionsGfxDynamicScale` | — | — |
| 200 | `OptionsUiFpsScaling` | — | — |
| 201 | `OptionsControlsResetRevision` | — | — |
| 202 | `OptionsWeaponAiming` | — | — |
| 203 | `DynamicMeshEnabled` | — | — |
| 204 | `DynamicMeshDistance` | — | — |
| 205 | `DynamicMeshLandClaimOnly` | — | — |
| 206 | `DynamicMeshLandClaimBuffer` | — | — |
| 207 | `DynamicMeshUseImposters` | — | — |
| 208 | `DynamicMeshMaxRegionCache` | — | — |
| 209 | `DynamicMeshMaxItemCache` | — | — |
| 210 | `TwitchBloodMoonAllowed` | — | — |
| 211 | `TwitchServerPermission` | — | — |
| 212 | `OptionsVehicleLookSensitivity` | — | — |
| 213 | `OptionsSelectionBoxAlphaMultiplier` | — | — |
| 214 | `PlaytestBiome` | — | — |
| 215 | `Language` | — | — |
| 216 | `LanguageBrowser` | — | — |
| 217 | `Region` | — | — |
| 218 | `ServerHistoryCache` | — | — |
| 219 | `OptionsVoiceInputDevice` | — | — |
| 220 | `OptionsVoiceOutputDevice` | — | — |
| 221 | `MaxChunkAge` | — | — |
| 222 | `SaveDataLimit` | — | — |
| 223 | `OptionsSubtitlesEnabled` | — | — |
| 224 | `OptionsIntroMovieEnabled` | — | — |
| 225 | `AllowSpawnNearBackpack` | — | — |
| 226 | `OptionsZoomAccel` | — | — |
| 227 | `UNUSED_NewGameSetDefaults` | — | — |
| 228 | `UNUSED_OptionsGfxGameplayResolutionWidth` | — | — |
| 229 | `UNUSED_OptionsGfxGameplayResolutionHeight` | — | — |
| 230 | `OptionsMumblePositionalAudioSupport` | — | — |
| 231 | `WebDashboardEnabled` | — | — |
| 232 | `WebDashboardPort` | — | — |
| 233 | `WebDashboardUrl` | — | — |
| 234 | `EnableMapRendering` | — | — |
| 235 | `OptionsAutoPartyWithFriends` | — | — |
| 236 | `OptionsQuestsAutoShare` | — | — |
| 237 | `OptionsQuestsAutoAccept` | — | — |
| 238 | `OptionsControllerTriggerEffects` | — | — |
| 239 | `MaxQueuedMeshLayers` | — | — |
| 240 | `OptionsControllerSensitivityX` | — | — |
| 241 | `OptionsControllerSensitivityY` | — | — |
| 242 | `OptionsControllerLookInvert` | — | — |
| 243 | `OptionsControllerJoystickLayout` | — | — |
| 244 | `OptionsControllerLookAcceleration` | — | — |
| 245 | `OptionsControllerZoomSensitivity` | — | — |
| 246 | `OptionsControllerLookAxisDeadzone` | — | — |
| 247 | `OptionsControllerMoveAxisDeadzone` | — | — |
| 248 | `OptionsControllerCursorSnap` | — | — |
| 249 | `OptionsControllerCursorHoverSensitivity` | — | — |
| 250 | `OptionsControllerVehicleSensitivity` | — | — |
| 251 | `OptionsControllerWeaponAiming` | — | — |
| 252 | `OptionsControllerAimAssists` | — | — |
| 253 | `OptionsChatCommunication` | — | — |
| 254 | `OptionsControlsSprintLock` | — | — |
| 255 | `OptionsDisableXmlEvents` | — | — |
| 256 | `DebugPanelsEnabled` | — | — |
| 257 | `OptionsControllerVibrationStrength` | — | — |
| 258 | `EulaVersionAccepted` | — | — |
| 259 | `EulaLatestVersion` | — | — |
| 260 | `OptionsGfxMotionBlurEnabled` | — | — |
| 261 | `IgnoreEOSSanctions` | — | — |
| 262 | `SkipSpawnButton` | — | — |
| 263 | `OptionsUiCompassUseEnglishCardinalDirections` | — | — |
| 264 | `OptionsGfxShadowQuality` | — | — |
| 265 | `QuestProgressionDailyLimit` | — | — |
| 266 | `OptionsControllerIconStyle` | — | — |
| 267 | `OptionsShowConsoleButton` | — | — |
| 268 | `SaveDataLimitType` | — | — |
| 269 | `OptionsCrossplay` | — | — |
| 270 | `AllowSpawnNearFriend` | — | — |
| 271 | `BiomeProgression` | — | — |
| 272 | `ServerMatchmakingGroup` | — | — |
| 273 | `OptionsGfxUpscalerMode` | — | — |
| 274 | `OptionsGfxFSRPreset` | — | — |
| 275 | `StormFreq` | — | — |
| 276 | `OptionsGfxFOV3P` | — | — |
| 277 | `OptionsGfxDefaultFirstPersonCamera` | — | — |
| 278 | `OptionsGfx3PCameraMode` | — | — |
| 279 | `OptionsPoiVolumesSkipDeleteConfirmation` | — | — |
| 280 | `CameraRestrictionMode` | — | — |
| 281 | `OptionsGfxCameraDistance3P` | — | — |
| 282 | `AISmellMode` | — | — |
| 283 | `OptionsControlsDefaultQuickAction` | — | — |
| 284 | `OptionsBindingsResetRevision` | — | — |
| 285 | `JarRefund` | — | — |
| 286 | `OptionsCrosshairEnabled` | — | — |
| 287 | `OptionsCrosshairScale` | — | — |
| 288 | `OptionsCrosshairColor` | — | — |
| 289 | `OptionsCrosshairOpacity` | — | — |
| 290 | `OptionsCrosshairADS` | — | — |
| 291 | `OptionsCrosshairDot3P` | — | — |
| 292 | `OptionsCrosshairThickness` | — | — |
| 293 | `OptionsCrosshairRangedEnabled` | — | — |
| 294 | `GameSaveStorageType` | — | — |
| 295 | `SandboxPreset` | — | — |
| 296 | `SandboxCode` | — | — |
| 297 | `UserWorldStorageType` | — | — |
| 298 | `DiscordFirstTimeInfoShown` | — | — |
| 299 | `DiscordDisabled` | — | — |
| 300 | `DiscordLastAccountType` | — | — |
| 301 | `DiscordAccessToken` | — | — |
| 302 | `DiscordRefreshToken` | — | — |
| 303 | `DiscordSelectedOutputDevice` | — | — |
| 304 | `DiscordSelectedInputDevice` | — | — |
| 305 | `DiscordOutputVolume` | — | — |
| 306 | `DiscordInputVolume` | — | — |
| 307 | `DiscordVoiceModePtt` | — | — |
| 308 | `DiscordVoiceVadModeAuto` | — | — |
| 309 | `DiscordVoiceVadThreshold` | — | — |
| 310 | `DiscordDmPrivacyMode` | — | — |
| 311 | `DiscordAutoJoinVoiceMode` | — | — |
| 312 | `ResetUnprotectedChunks` | — | — |
| 313 | `GameWorldLocationType` | — | — |
| 314 | `OptionsGfxLimitFpsInGame` | — | — |
| 315 | `DiscordMuteDmNotifications` | — | — |
| 316 | `Last` | — | — |

## Outstanding evidence checks

No direct installation (Steam depot about 13 GiB transfer per OS), running server, generated V3.5 file, runtime OpenAPI, real command help, binary-derived current schema or actual world migration/restore tested. Direct wiki/support HTML acquisition returned HTTP 403; search-index content and pinned repository evidence were used instead. Stock source may add/remove keys in V3.5; use the official release, exact installed build and actual config/OpenAPI/help to validate before implementation. No third-party template, codec, launcher, game assembly or proprietary gameplay asset is adopted. All clients, server files, assets, mod packs, backups and player data remain outside public Git. See [capability inventory](7-DAYS-TO-DIE-CAPABILITY-INVENTORY.md).
