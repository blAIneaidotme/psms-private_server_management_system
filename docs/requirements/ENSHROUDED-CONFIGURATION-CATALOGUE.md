# Enshrouded — versioned configuration and operating-interface catalogue

**Research date:** 2026-12-17. Companion to [Enshrouded capability inventory](ENSHROUDED-CAPABILITY-INVENTORY.md). Documentary discovery, not a generated configuration, deployment recipe, dependency selection, runtime test or license grant. No server/client binary, save or credential acquired. Fields are evidence paths and values, not recommended settings.

## Source and version hierarchy

- **E1** Keen Games [Dedicated Server Configuration](https://enshrouded.zendesk.com/hc/en-us/articles/16055441447709-Dedicated-Server-Configuration), 2025-02-21.
- **E2** Keen Games [Server Gameplay Settings](https://enshrouded.zendesk.com/hc/en-us/articles/20453241249821-Server-Gameplay-Settings), full example identified as 0.9.0.0 (2025-11-10).
- **E3** Keen Games [Server Roles Configuration](https://enshrouded.zendesk.com/hc/en-us/articles/19191581489309-Server-Roles-Configuration), 2025-11-10; examples span successive role changes.
- **E4** Keen Games [1.0 release change log](https://enshrouded.com/en-US/news/release-trailer-changelog-everything-you-need-to-wait-for-tomorrow), 2026-10-14; release 10-15. [Official launch FAQ](https://enshrouded.com/en-US/FAQ) and [save management](https://enshrouded.zendesk.com/hc/en-us/articles/17764283835677-Save-Game-Management), December 2026.
- **E5** Keen Games December 2026 patch notes ([1.0.2.0](https://enshrouded.com/en-US/news/changelog-for-patch-2) and subsequent hotfixes; [official news index](https://enshrouded.com/en-US/news)). Fishing difficulty moved to per-player setting in Patch #2.
- **E6** Secondary [PinDrop 1.0.2.0 readme / game-data comparison](https://pindrop.gg/enshrouded/dedicated-server/config) and [Space-node December 9 settings guide](https://space-node.net/blog/enshrouded-server-settings-configuration-guide-2026). PinDrop claims extraction from shipped server readme and game resources; not independently extracted here; verify actual package. Older official docs are authoritative for the older release, not necessarily December 2026.
- **E7** Optional community wrapper [mornedhels/enshrouded-server](https://github.com/mornedhels/enshrouded-server/tree/93b8c7faa7559ff4a99d826a0c0fc1f31ca2a960), 2026-11-06. Pinned source and docs inspected, not run: README, role/difficulty documents, default scripts (bootstrap, updater, backup, common), Wine/Proton updater/bootstrap/server, supervisord and security-hardening docs. Its difficulty docs identify bundled readme 1.0.0.0. Wrapper behavior is not native or publisher-supported behavior.
- **E8** [SteamDB dedicated package depots](https://steamdb.info/app/2278520/depots/), secondary Steam metadata; public app 2278520 build 27410843 (2026-12-15). Version 1.0.2.5, internal game version 1326332, separate from Steam BuildID. No actual shipped JSON, readme, manifest, executable or game-data extraction performed here.

## Native host JSON (14 currently documented/example top-level paths)

Generated beside enshrouded_server.exe if absent. Existing file may be rewritten or migrated by engine; inspect before changing, use offline modification and validate effective result after start. Do not delete or replace a production file with a generic example on failure. Invalid JSON may prevent startup; numeric range and unsupported option handling need real-build verification. Preserve unknown fields and exact types; use a build-specific schema; preserve all secrets separately from Git.

| JSON path | Default/example | Meaning / validation |
|---|---|---|
| `name` | `Enshrouded Server` | `string; public discovery name` |
| `saveDirectory` | `./savegame` | `world persistence path` |
| `logDirectory` | `./logs` | `log path; archived logs in backup` |
| `ip` | `0.0.0.0` | `IPv4 bind address; not WAN advertisement` |
| `queryPort` | `15637` | `integer, configurable Steam query endpoint` |
| `slotCount` | `16` | `integer 1–16 PC` |
| `tags` | `[]` | `string array, discovery tags; supported values need current build` |
| `voiceChatMode` | `Proximity` | `Proximity / Global` |
| `enableVoiceChat` | `false` | `boolean` |
| `enableTextChat` | `false` | `boolean` |
| `gameSettingsPreset` | `Default` | `Default / Relaxed / Hard / Survival / Custom` |
| `gameSettings` | `object` | `typed nested keys; only Custom uses individual values` |
| `userGroups` | `array` | `role records; per-role secrets` |
| `bannedAccounts` | `[]` | `server moderation state array; exact element shape/unban interface must be verified` |
 
Ten scalar fields (including preset), one tags array, one gameplay object, one role array, one ban array. E1 documents ten scalars, E2/E6 show tags and expanded structure. Historical top-level password is superseded by userGroups. Legacy gamePort 15636 appears in older references and wrapper defaults, not current E6 JSON; never expose/configure as a confirmed current native key without validation. UDP query port and live game transport may be different; test actual endpoints and platform discovery rather than infer static port pairs. Steam authentication and network prerequisites are independent of server name/port.

## Gameplay settings: 37 current explicit key leads, one removed historical key, one additional unresolved 1.0 setting

All rows under gameSettings, only effective in Custom. Four named presets plus Custom; the named modes may differ materially across versions. Defaults/ranges combine E2, E4, E6, E7, not a single authoritative 1.0.2.5 schema. Readme/game-data range discrepancies are intentionally retained. Percent-style UI factors are ratios in JSON, time intervals integer nanoseconds. Do not clamp silently. Current secondary listing confirms 37 named keys including flameLevelFogRemoval; legacy 0.9 uses fishingDifficulty instead of that key. Updraft charge duration confirmed by release note but no stable dedicated-server JSON name/range verified. Do not invent one.
 
| Key | Default/example | Allowed range/values (evidence) | Meaning |
|---|---|---|---|
| `playerHealthFactor` | `1` | `0.25–4` | `Player maximum health` |
| `playerManaFactor` | `1` | `0.25–4` | `Player maximum mana` |
| `playerStaminaFactor` | `1` | `0.25–4` | `Player maximum stamina` |
| `playerBodyHeatFactor` | `1` | `0.5–2; legacy listed 0.5/1/1.5/2` | `Cold exposure tolerance` |
| `playerDivingTimeFactor` | `1` | `0.5–2 readme; 0.75–2 reported game-data range` | `Underwater oxygen` |
| `enableDurability` | `true` | `boolean` | `Equipment wear` |
| `enableStarvingDebuff` | `false` | `boolean` | `Starvation penalty` |
| `foodBuffDurationFactor` | `1` | `0.5–2` | `Food buff duration` |
| `fromHungerToStarving` | `600000000000` | `300000000000–1200000000000 ns (5–20 min)` | `Hunger-to-starvation interval` |
| `shroudTimeFactor` | `1` | `0.5–2` | `Shroud exposure duration` |
| `tombstoneMode` | `AddBackpackMaterials` | `AddBackpackMaterials / Everything / NoTombstone` | `Death item retention/drop policy` |
| `enableGliderTurbulences` | `true` | `boolean` | `Glider turbulence` |
| `weatherFrequency` | `Normal` | `Disabled / Rare / Normal / Often` | `Weather frequency` |
| `miningDamageFactor` | `1` | `0.5–2` | `Mining damage/yield rate` |
| `plantGrowthSpeedFactor` | `1` | `0.25–2` | `Plant growth` |
| `resourceDropStackAmountFactor` | `1` | `0.25–2` | `Harvest/resource stack sizes` |
| `factoryProductionSpeedFactor` | `1` | `0.25–2` | `Station production speed` |
| `perkUpgradeRecyclingFactor` | `0.5` | `0–1; official older prose lists 0.1 default, generated sample 0.5` | `Recycling of upgrade materials` |
| `perkCostFactor` | `1` | `0.25–2` | `Upgrade resource cost` |
| `experienceCombatFactor` | `1` | `0.25–2` | `Combat experience` |
| `experienceMiningFactor` | `1` | `0–2` | `Mining experience` |
| `experienceExplorationQuestsFactor` | `1` | `0.25–2` | `Exploration/quest experience` |
| `randomSpawnerAmount` | `Automatic (current secondary); Normal (legacy)` | `Automatic / Few / Normal / Many / Extreme` | `Nearby-party-scaled encounters or fixed population option` |
| `aggroPoolAmount` | `Normal` | `Few / Normal / Many / Extreme` | `Concurrent enemy aggression` |
| `enemyDamageFactor` | `1` | `0.25–5 readme; 0.25–2.5 reported game-data range` | `Enemy damage; 1.0 balance changes` |
| `enemyHealthFactor` | `1` | `0.25–4` | `Enemy health` |
| `enemyStaminaFactor` | `1` | `0.5–2` | `Enemy stamina` |
| `enemyPerceptionRangeFactor` | `1` | `0.5–2` | `Enemy detection` |
| `bossDamageFactor` | `1` | `0.2–5` | `Boss damage` |
| `bossHealthFactor` | `1` | `0.2–5 readme; 0.2–4 reported game-data range` | `Boss health` |
| `threatBonus` | `1` | `0.25–4` | `Player threat` |
| `pacifyAllEnemies` | `false` | `boolean` | `Enemy aggression disabled` |
| `tamingStartleRepercussion` | `LoseSomeProgress` | `KeepProgress / LoseSomeProgress / LoseAllProgress` | `Taming failure penalty` |
| `dayTimeDuration` | `1800000000000` | `120000000000–3600000000000 ns (2–60 min)` | `Day length; default 30 min` |
| `nightTimeDuration` | `720000000000` | `120000000000–3600000000000 ns (2–60 min)` | `Night length; default 12 min` |
| `curseModifier` | `Normal` | `Easy / Normal / Hard` | `Curse frequency/policy` |
| `flameLevelFogRemoval` | `11` | `0–20 integer readme; 1–11 reported game-data range` | `1.0 minimum Flame tier for pushing back Shroud via altar placement` |
| `fishingDifficulty` (historical) | Normal | VeryEasy / Easy / Normal / Hard / VeryHard | 0.9 and 1.0.0.0 world value; Patch #2 1.0.2.0 changes to individual player setting; do not manage as current world setting |
| Updraft charge duration (key unresolved) | unknown | unknown | E4 confirms configurability; current JSON/readme mapping and dedicated-server behavior unresolved |

Important preset controls: do not infer preset effective values simply from stored custom fields. Changes to spawn mechanics (Automatic scales with players nearby, not total session slots), enemy balance and progress may change semantics without renaming JSON. Preserve exact units; 600000000000 ns = 10 minutes. For diving, enemy damage, boss health and Flame removal thresholds, E6 reports contradictory ranges from the shipped 1.0.2.0 readme and game resources; enumerate both, inspect current server and test observed effective value before approval. E2 itself has inconsistent recycling default. E7 still exposes removed fishingDifficulty and older spawn choices, which is evidence of version drift, not reason to write obsolete fields.

## Access and session roles (8 per-group fields)

| Field | Type | Meaning |
|---|---|---|
| `name` | `string` | `display name; not an account ID` |
| `password` | `string` | `role secret, generated in native first run; blank unsafe for privileged roles` |
| `canKickBan` | `boolean` | `in-game moderation` |
| `canAccessInventories` | `boolean` | `containers and workstations` |
| `canEditWorld` | `boolean` | `outside-base environmental editing` |
| `canEditBase` | `boolean` | `building/editing bases` |
| `canExtendBase` | `boolean` | `Flame altar placement/removal/extension; verify restrictions` |
| `reservedSlots` | `integer` | `capacity reserved from total; not extra player slots` |

Native contemporary example four groups: Admin (all five booleans true), Friend (inventory/world/base true, kick/ban and extend false), Guest (world true, other four false), Visitor (all five false). Exact role names may vary (Helper vs Guest in older descriptions). Reserved slots zero in the current example; generated random passwords are not the blank placeholders in web examples. Role permissions are configurable, so display name is not authority. E3's older examples include different permission flags and slot reservations; preserve supplied values rather than hard-code a preset. Separate role secret identity, player platform account identity, server operator authority, PSMS identity; do not equate them. Test duplicate/blank passwords, precedence, no-password/public join, role rotation/rejoin, reserved-slot totals and capacity, and kick/ban persistence in an isolated world. Visitor may still play; do not imply a permission is spectator mode. Native ban array mutation/element schema, unban workflow, allowlist and per-account grants are unresolved. Native group edits restart/rejoin behavior must be verified. E4 explicitly differentiates 1.0 peer-hosting (one join password, persistent per-character promotion/demotion) from dedicated group-password hosting (no interactive promotion/demotion).

## Optional wrapper inventory (pinned E7)

README lists 22 explicit environment variable names, including deprecated password; 7 command hooks. Group-indexed role suffixes (8): NAME, PASSWORD, CAN_KICK_BAN, CAN_ACCESS_INVENTORIES, CAN_EDIT_WORLD, CAN_EDIT_BASE, CAN_EXTEND_BASE, RESERVED_SLOTS; prefix SERVER_ROLE_<index>_ starts at index zero; custom groups differ from generated presets. Wrapper documentation lists 39 SERVER_GS_ suffix rows including PRESET (listed below); this is not an additional current set of native gameplay settings. Some defaults and key choices are stale relative to 1.0.2.0. Do not install or select this wrapper merely to gain these interfaces.

- README host/update/backup/restart/identity variables: `SERVER_NAME`, `SERVER_SLOT_COUNT`, `SERVER_TAGS`, `SERVER_QUERYPORT`, `SERVER_IP`, `SERVER_SAVE_DIR`, `SERVER_LOG_DIR`, `SERVER_VOICE_CHAT_MODE`, `SERVER_ENABLE_VOICE_CHAT`, `SERVER_ENABLE_TEXT_CHAT`, `PUID`, `PGID`, `UPDATE_CRON`, `UPDATE_CHECK_PLAYERS`, `BACKUP_CRON`, `BACKUP_DIR`, `BACKUP_MAX_COUNT`, `RESTART_CRON`, `RESTART_CHECK_PLAYERS`, `GAME_BRANCH`, `STEAMCMD_ARGS`, `SERVER_PASSWORD (deprecated)`.
- README hooks: `BOOTSTRAP_HOOK`, `UPDATE_PRE_HOOK`, `UPDATE_POST_HOOK`, `BACKUP_PRE_HOOK`, `BACKUP_POST_HOOK`, `RESTART_PRE_HOOK`, `RESTART_POST_HOOK`. Shell execution authority; hooks are code, not harmless configuration. Retain separate approval, credential redaction and execution identity.
- Difficulty suffixes: `PRESET`, `PLAYER_HEALTH_FACTOR`, `PLAYER_MANA_FACTOR`, `PLAYER_STAMINA_FACTOR`, `PLAYER_BODY_HEAT_FACTOR`, `PLAYER_DIVING_TIME_FACTOR`, `ENABLE_DURABILITY`, `ENABLE_STARVING_DEBUFF`, `FOOD_BUFF_DURATION_FACTOR`, `FROM_HUNGER_TO_STARVING`, `SHROUD_TIME_FACTOR`, `FLAME_LEVEL_FOG_REMOVAL`, `ENABLE_GLIDER_TURBULENCES`, `WEATHER_FREQUENCY`, `FISHING_DIFFICULTY`, `RANDOM_SPAWNER_AMOUNT`, `MINING_DAMAGE_FACTOR`, `PLANT_GROWTH_SPEED_FACTOR`, `RESOURCE_DROP_STACK_AMOUNT_FACTOR`, `FACTORY_PRODUCTION_SPEED_FACTOR`, `PERK_UPGRADE_RECYCLING_FACTOR`, `PERK_COST_FACTOR`, `EXPERIENCE_COMBAT_FACTOR`, `EXPERIENCE_MINING_FACTOR`, `EXPERIENCE_EXPLORATION_QUESTS_FACTOR`, `AGGRO_POOL_AMOUNT`, `ENEMY_DAMAGE_FACTOR`, `ENEMY_HEALTH_FACTOR`, `ENEMY_STAMINA_FACTOR`, `ENEMY_PERCEPTION_RANGE_FACTOR`, `BOSS_DAMAGE_FACTOR`, `BOSS_HEALTH_FACTOR`, `THREAT_BONUS`, `PACIFY_ALL_ENEMIES`, `TAMING_STARTLE_REPERCUSSION`, `DAY_TIME_DURATION`, `NIGHT_TIME_DURATION`, `TOMBSTONE_MODE`, `CURSE_MODIFIER`.
- Additional script-only leads: SERVER_PORT (legacy default 15636, not current JSON mapping), WINEDEBUG, GAME_BRANCH/STEAMCMD_ARGS runtime details, WINEPREFIX/WINEARCH/WINEPATH or Proton prefix paths. README default STEAMCMD_ARGS validate vs defaults script composed branch + validate; exact CLI resolution requires verification. No claim that all documented variables succeed with current build.
- Wine and Proton updater scripts request Windows SteamCMD content, anonymous login, app 2278520. Default branch public; manifest parser verifies appid and target build when known; if target unavailable accepts installed valid manifest without target comparison. Retry removes Steam manifest directory; not an authorized rollback. Do not copy this behavior uncritically.
- Startup uses wrapper scripts and supervisord; native executable is launched via wine or proton runinprefix. Management programs include bootstrap, server, updater, backup, restart, force-update, reset-roles and cron. Unix socket supervisor control is a wrapper facility; not RCON; keep it isolated. Supervisord autorestart and separate cron policies may conflict with manual maintenance/stop. Role reset is privileged and potentially destructive.
- Common player check queries A2S player responses on localhost; when check enabled, unknown or non-empty population blocks update/restart (verify each script). Default check false. A2S roster/count behavior may be incomplete; unknown does not imply empty. No command execution over A2S.
- Wrapper backup script detects world0.ksd, archives world*.ksd; otherwise parses legacy 3ad85aea-index latest, rewrites index and copies latest rotated save. It omits other backup generations, config and moderation data; independent complete-state recovery must include them. ZIP format, backup count policy (0 unlimited), hooks, live-copy consistency and destination permissions are separate concerns. No restore proof.
- Wine/Proton stop scripts try SIGINT, wait in 6-second checks with 60-second escalation intervals to TERM/KILL; supervisord stopwaitsecs 90, compose recommended 90. The scripts' process matching can affect multiple matching processes inside the same namespace; never assume safe multi-instance sharing or graceful flush. Distinguish normal exit, forced exit and state consistency.
- Bootstrap merges selected JSON fields; tags validation string array and atomic temporary-file replacement; other key updates use jq and write-back. Unspecified role fields preserved; new wrapper role starts with default label and empty secret, limited permissions and omitted canEditWorld. Verify effective policy. Direct config editing may contend with env-versus-file ownership. Wrapper security docs run supervisor/root bootstrap with lower-privilege game identity; container capabilities and accessible socket must be reviewed. No wrapper adoption decision.
- Images/tags include stable/development Wine and Proton variants, latest mutable vs version-tag pinned. Digest, integrity, licenses, Windows compatibility, updates, build matching, prefix persistence and resource overhead require explicit validation.

## Native admin / query surface and third-party extension boundaries

- PC server browser, Steam server favorites/query; read-only status from A2S (candidate INFO/PLAYER, RULES not confirmed). Logs/console output, process controls, offline JSON and in-game kick/ban are supported evidence surfaces. No verified native RCON, telnet, command console input, REST, SDK, Workshop distribution or general live remote admin APIs. Secondary [dedicated server configuration](https://guildorder.com/games/enshrouded/wiki/dedicated-server-configuration) and [console and logs](https://wdcgamegrid.com/knowledge-base/games/enshrouded/enshrouded-console-and-logs) corroborate absence. Recheck actual current release rather than invent unsupported controls.
- Official [FAQ](https://enshrouded.zendesk.com/hc/en-us/articles/9223654187805-Frequently-Asked-Questions) does not promise mod support. Optional upstream evidence leads: [EML / Brabb3l kfc-parser](https://github.com/Brabb3l/kfc-parser/tree/16708594d686b030d909f2d835b199d879ea9ad8) v0.2.0 (2026-10-16), community proxy DLL and mods folder, assets/Lua; [Enshwick](https://github.com/enshwick/enshwick/tree/c57d3b9824d3799222497d1389fefd063188fbf8) alpha framework for PC/dedicated servers, Rust/Luau/C/C++/data; [shroudlink](https://github.com/bjck/shroudlink/tree/821210f719d3054e8fccd1443bee28b5edd679de) dedicated-server framework and optional client add-on, build-specific component data. These are source/README and commit metadata leads, not code audits, current-build support guarantees or permissions to distribute game resources. Other community loaders exist; no exhaustive list of individual mods intended. Enumerate extension version, source hash, licenses, target process, DLL/addon load mechanism, server/client dependency, interoperability, rollback, save effects and untrusted code permissions before use. No implicit enabling.

## Coverage closure and runtime validation backlog

Documentary entry complete. Verify actual 1.0.2.5 server package schema, bundled readme, key defaults/ranges/preset semantics, updraft mapping, tag options, all role and ban behavior, port binding vs actual route, platform and version handshake, startup/stop/save lifecycle, filesystem format conversion, backup restore and resource behavior in isolated deployment later. Windows official and compatibility Linux are distinct profiles; PS5 self-hosting/cross-platform not confirmed. No game binary executed. Evidence counts: 14 top-level paths, 37 current named gameplay keys, 1 historical removed key, 1 unresolved world-setting mapping, 8 group fields, 22 optional wrapper env names, 7 hooks, 8 indexed role suffixes, 39 optional difficulty suffixes. These are evidence counts, not additional independent capability groups.
