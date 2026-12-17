# NWNX:EE upstream plugin and NWScript catalogue

2026-12-16 — supplemental evidence for [NWN capability inventory](NEVERWINTER-NIGHTS-EE-CAPABILITY-INVENTORY.md). Scope is upstream master commit [4674a24f8b3195e6bea782e1cdd0b2ce733b6491](https://github.com/nwnxee/unified/commit/4674a24f8b3195e6bea782e1cdd0b2ce733b6491), Git tree 99cb6de7779c73b095acd5ddafd58c717608b9af. Complete returned tree: 2,152 entries; no truncation. 49 plugin directories, 48 README files inspected, and Store's NWScript source inspected in lieu of README. This is source evidence, not a loaded-plugin or runtime compatibility test. Not all plugin directories are necessarily built/enabled in a given distribution. GPL-3.0 text identified at LICENSE blob f288702d2fa16d3cdf0035b15a9fcbc552cd88e7; game server license separate. CMake explicitly targets 8193.37-17 and the publisher Linux executable MD5 matches README. Do not equate master with released binary artifacts.

## Directory-level catalogue

| Plugin | Operational/customization scope | Matched script declarations | Source |
|---|---|---:|---|
| Administration | Password, moderation, server and module identity, rules and shutdown | 30 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Administration/README.md) |
| Appearance | Per-player creature appearance overrides | 2 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Appearance/README.md) |
| Area | Area properties and transitions | 47 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Area/README.md) |
| Chat | Chat interception and dispatch | 9 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Chat/README.md) |
| Compiler | Batch script compilation, optionally exits on completion | 0 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Compiler/README.md) |
| Creature | Creature properties and modifications | 159 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Creature/README.md) |
| Damage | Damage event and modification hooks | 7 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Damage/README.md) |
| Diagnostics | Diagnostics and optional memory sanitizer | 0 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Diagnostics/README.md) |
| Dialog | Dialogue properties and event information | 7 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Dialog/README.md) |
| DotNET | Managed-language scripting and external assemblies | 0 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/DotNET/README.md) |
| ELC | Character and item validation replacement | 12 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/ELC/README.md) |
| Effect | Effect manipulation | 12 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Effect/README.md) |
| Encounter | Encounter controls | 22 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Encounter/README.md) |
| Events | Event subscriptions and dispatch | 20 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Events/README.md) |
| Experimental | Gated experimental server changes | 0 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Experimental/README.md) |
| Feat | Custom feats and modifiers | 3 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Feat/README.md) |
| Feedback | Combat, journal and feedback filtering | 8 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Feedback/README.md) |
| HTTPClient | Outbound HTTP requests and callbacks | 2 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/HTTPClient/README.md) |
| Item | Item properties and state | 18 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Item/README.md) |
| ItemAppearance | Item appearance catalogues and overrides | 11 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/ItemAppearance/README.md) |
| ItemProperty | Built-in item-property manipulation | 3 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/ItemProperty/README.md) |
| MaxLevel | Extends configurable level limit beyond base 40 (up to 60) | 0 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/MaxLevel/README.md) |
| Metrics_InfluxDB | InfluxDB profiling output | 0 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Metrics_InfluxDB/README.md) |
| NWSQLiteExtensions | Built-in SQLite extensions | 1 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/NWSQLiteExtensions/README.md) |
| NoStack | Bonus stacking policy | 1 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/NoStack/README.md) |
| Object | Object property and variable manipulation | 65 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Object/README.md) |
| Optimizations | Performance and caching changes | 0 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Optimizations/README.md) |
| Player | Player state, persistent location and commands | 77 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Player/README.md) |
| Profiler | Instrumentation and profiling | 2 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Profiler/README.md) |
| Race | Race/subrace rules | 7 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Race/README.md) |
| Redis | Redis and pub/sub integration | 229 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Redis/README.md) |
| Rename | Display and player naming policy | 3 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Rename/README.md) |
| Resources | Resource providers and custom HAK/TLK lists | 0 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Resources/README.md) |
| Reveal | Control of stealth reveals | 2 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Reveal/README.md) |
| Ruby | Arbitrary Ruby execution | 1 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Ruby/README.md) |
| SQL | Database access and persistence | 20 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/SQL/README.md) |
| SWIG | Native bindings for other languages | 0 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/SWIG/README.md) |
| ServerLogRedirector | Server logs routed to NWNX logging | 0 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/ServerLogRedirector/README.md) |
| SkillRanks | Skill-rank calculations and custom feats | 10 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/SkillRanks/README.md) |
| Store | Store restrictions and price management | 10 | No README; script source |
| ThreadWatchdog | Stall detection/termination | 0 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/ThreadWatchdog/README.md) |
| Tileset | Tileset and runtime area-generation properties | 15 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Tileset/README.md) |
| Tracking | Game activity metrics | 0 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Tracking/README.md) |
| Tweaks | Rule/engine tweaks and fixes | 0 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Tweaks/README.md) |
| Util | Utility functions and startup scripts | 47 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Util/README.md) |
| Visibility | Per-player/global object visibility | 2 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Visibility/README.md) |
| Watchcat | Stall diagnosis and process termination | 1 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Watchcat/README.md) |
| Weapon | Weapon properties and custom weapon feats | 21 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Weapon/README.md) |
| WebHook | Outbound HTTPS webhooks | 3 | [README](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/WebHook/README.md) |

## Environment-variable discovery

The following are distinct uppercase NWNX-prefixed identifiers encountered in each README, not all environment variables: examples contain constants/events as well. Preserve distinctions in future adapter work; read each linked table and implementation for type, range, default, effects, dependency and activation. Some READMEs use unprefixed variable names (e.g. DotNET, Ruby, Tracking); apply upstream prefix rules rather than treating the index as exhaustive. Every plugin may have common SKIP and LOG_LEVEL settings. See [Core](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Core/README.md).

- Administration (blob b9ad0ce6cafae34c1ca0627e94fb221c5cc2949d): No uppercase prefixed identifier in README.
- Appearance (blob f27f9a0928ed9c917f77bdee1ef9133d800ad948): No uppercase prefixed identifier in README.
- Area (blob 0b4bad7c33de6eeaeb13e652ce19149a38343202): No uppercase prefixed identifier in README.
- Chat (blob 37e0e26ef40a202b2aa472fc4291203c63048c8c): NWNX_CHAT_CHAT_SCRIPT
- Compiler (blob c62c2e37d9a97d713485f8810b25b0fbda0706e0): NWNX_COMPILER_SRC_DIR, NWNX_COMPILER_OUT_DIR, NWNX_COMPILER_CLEAN_COMPILE, NWNX_COMPILER_CONTINUE_ON_ERROR, NWNX_COMPILER_EXIT_ON_COMPLETE, NWNX_COMPILER_GENERATE_DEBUGGER_OUTPUT, NWNX_COMPILER_OPTIMIZATION_FLAGS
- Creature (blob bc682771a495de04721960a8503559b5d334fbed): No uppercase prefixed identifier in README.
- Damage (blob 045b9737da6be6d4695aeeb71b141dfd7467c69c): No uppercase prefixed identifier in README.
- Diagnostics (blob d50e940883b0409dd746256edfb3ad96d561bbf4): NWNX_DIAGNOSTICS_MEMORY_SANITIZER
- Dialog (blob f56e83e11d14700953d1e3955684c44f3b971f63): No uppercase prefixed identifier in README.
- DotNET (blob 1993766cc76489a88922cd93c8b76dc547e74e73): NWNX_DOTNET_ASSEMBLY, NWNX_DOTNET_NETHOST_PATH, NWNX_DOTNET_ENTRYPOINT, NWNX_DOTNET_METHOD, NWNX_EXPORT
- Effect (blob bbdc278955f67a7219bd3a151666ce74a48fbb95): NWNX_EFFECT_EXTEND_DURATION_TYPE
- ELC (blob 1db0ba1a7b901fc708d1f4634bdd7757dc9ef5b2): NWNX_ELC_ELC_SCRIPT, NWNX_ELC_CUSTOM_ELC_CHECK, NWNX_ELC_ENFORCE_DEFAULT_EVENT_SCRIPTS, NWNX_ELC_ENFORCE_EMPTY_DIALOG_RESREF, NWNX_ELC_ENFORCE_CASTER_PRIMARY_STAT_IS_11, NWNX_ON_ELC_VALIDATE_CHARACTER_BEFORE, NWNX_ON_ELC_VALIDATE_CHARACTER_AFTER, NWNX_ELC_SUBTYPE_MIN_EQUIP_LEVEL, NWNX_ELC_VALIDATION_FAILURE_TYPE_CHARACTER, NWNX_ELC_SUBTYPE_COLORED_NAME, NWNX_ELC_VALIDATION_FAILURE_TYPE_ITEM, NWNX_ELC_VALIDATION_FAILURE_TYPE_SKILL, NWNX_ELC_VALIDATION_FAILURE_TYPE_FEAT, NWNX_ELC_SUBTYPE_FEAT_REQUIRED_ABILITY_VALUE_NOT_MET, NWNX_ELC_VALIDATION_FAILURE_TYPE_SPELL, NWNX_ELC_VALIDATION_FAILURE_TYPE_CUSTOM
- Encounter (blob 51584972798fcac73f320601334e72880d585aac): No uppercase prefixed identifier in README.
- Events (blob 1c95a69149bb0e600336bb649511a0551854315b): NWNX_ON_ITEMPROPERTY_EFFECT_APPLIED_BEFORE, NWNX_ON_ITEMPROPERTY_EFFECT_REMOVED_BEFORE
- Experimental (blob f19376241cc6b8e559f16089702eaa0e35b72455): NWNX_CORE_LOAD_EXPERIMENTAL_PLUGIN, NWNX_EXPERIMENTAL_SUPPRESS_PLAYER_LOGIN_INFO, NWNX_EXPERIMENTAL_ADJUST_REPUTATION_FIX, NWNX_EXPERIMENTAL_DISABLE_LEVELUP_VALIDATION, NWNX_EXPERIMENTAL_UNHARDCODE_RANGER_DUALWIELD, NWNX_EXPERIMENTAL_IGNORE_MODULE_VERSION, NWNX_EXPERIMENTAL_END_COMBATROUND_AFTER_SPELLCAST, NWNX_EXPERIMENTAL_UFM_HOTFIX
- Feat (blob 5bac394d84c78da9bb239570436bdad3b9f39b6f): NWNX_FEAT_SHOW_EFFECT_ICON, NWNX_FEAT_CUSTOM_SPELL_ID, NWNX_FEAT_MODIFIER_AB, NWNX_FEAT_MODIFIER_ABILITY, NWNX_FEAT_MODIFIER_ABVSRACE, NWNX_FEAT_MODIFIER_AC, NWNX_FEAT_MODIFIER_ACVSRACE, NWNX_FEAT_MODIFIER_ARCANESPELLFAILURE, NWNX_FEAT_MODIFIER_BONUSSPELL, NWNX_FEAT_MODIFIER_CONCEALMENT, NWNX_FEAT_MODIFIER_DAMAGE, NWNX_FEAT_MODIFIER_DMGREDUCTION, NWNX_FEAT_MODIFIER_DMGRESIST, NWNX_FEAT_MODIFIER_DMGIMMUNITY, NWNX_FEAT_MODIFIER_HASTE, NWNX_FEAT_MODIFIER_IMMUNITY, NWNX_FEAT_MODIFIER_MOVEMENTSPEED, NWNX_FEAT_MODIFIER_REGENERATION, NWNX_FEAT_MODIFIER_SAVE, NWNX_FEAT_MODIFIER_SAVEVSRACE, NWNX_FEAT_MODIFIER_SAVEVSTYPE, NWNX_FEAT_MODIFIER_SEEINVISIBLE, NWNX_FEAT_MODIFIER_SPELLIMMUNITY, NWNX_FEAT_MODIFIER_SRCHARGEN, NWNX_FEAT_MODIFIER_SRINCLEVEL, NWNX_FEAT_MODIFIER_SPELLSAVEDC, NWNX_FEAT_MODIFIER_SPELLSAVEDCFORSCHOOL, NWNX_FEAT_MODIFIER_SPELLSAVEDCFORSPELL, NWNX_FEAT_MODIFIER_TRUESEEING, NWNX_FEAT_MODIFIER_ULTRAVISION, NWNX_FEAT_MODIFIER_VISUALEFFECT
- Feedback (blob e10bd084573dbff93be75b61a45bd8c776789288): No uppercase prefixed identifier in README.
- HTTPClient (blob 75abe023839b58d891db005348c291701f53dbfe): NWNX_HTTPCLIENT_CLIENT_REQUEST_TIMEOUT, NWNX_ON_HTTPCLIENT_SUCCESS, NWNX_ON_HTTPCLIENT_FAILED, NWNX_HTTPCLIENT_REQUEST_METHOD_POST, NWNX_HTTPCLIENT_AUTH_TYPE_BASIC, NWNX_HTTPCLIENT_CONTENT_TYPE_JSON, NWNX_HTTPCLIENT_REQUEST_METHOD_GET
- Item (blob b96705f6107517357c16d7c8adca01d04cf3e8cc): No uppercase prefixed identifier in README.
- ItemAppearance (blob 84811afbb1d817d0e136768a838503e7fdbcff7a): No uppercase prefixed identifier in README.
- ItemProperty (blob 5ca87e8000281b3997f2b8217a24f6a391d69ecf): No uppercase prefixed identifier in README.
- MaxLevel (blob 66de6ec92a88bae4ace262a792fd421db4852c93): NWNX_MAXLEVEL_MAX, NWNX_ELC, NWNX_ON_LEVEL_DOWN_AFTER, NWNX_ON_CHARACTER_SHEET_OPEN_BEFORE
- Metrics_InfluxDB (blob 9d33797df367b0046b07109098deff97481a0cf0): NWNX_METRICS_INFLUXDB_HOST, NWNX_METRICS_INFLUXDB_PORT
- NoStack (blob d09adbce6affc065b43e8e12af4c59e30ad79673): NWNX_NOSTACK_, NWNX_NOSTACK_SPELL_DEFAULT_TYPE, NWNX_NOSTACK_ITEM_DEFAULT_TYPE, NWNX_NOSTACK_ALWAYS_STACK_PENALTIES, NWNX_NOSTACK_SEPARATE_INVALID_OID_EFFECTS, NWNX_NOSTACK_IGNORE_SUPERNATURAL_INNATE, NWNX_NOSTACK_ABILITY, NWNX_NOSTACK_SKILL, NWNX_NOSTACK_SAVINGTHROW, NWNX_NOSTACK_ATTACKBONUS
- NWSQLiteExtensions (blob e5ad384c6f7cda291046bf30ca7049ecef4bb4d7): NWNX_NWSQLITEEXTENSIONS_ENABLE_DATABASE_ON_ALL_OBJECT_TYPES, NWNX_NWSQLITEEXTENSIONS_ENABLE_MERSENNE_TWISTER_FUNCTIONS, NWNX_NWSQLITEEXTENSIONS_ENABLE_2DA_VIRTUAL_TABLE_MODULE
- Object (blob bea4296c48dcecdd80ae3517afe276dfcd3fc3aa): No uppercase prefixed identifier in README.
- Optimizations (blob 6c4f27b0f9cbb3270d61d1746801c3695a0d9294): NWNX_OPTIMIZATIONS_ASYNC_LOG_FLUSH, NWNX_OPTIMIZATIONS_GAME_OBJECT_LOOKUP, NWNX_OPTIMIZATIONS_PLAYER_LOOKUP, NWNX_OPTIMIZATIONS_LUO_LOOKUP, NWNX_OPTIMIZATIONS_ALTERNATE_GAME_OBJECT_UPDATE, NWNX_OPTIMIZATIONS_CACHE_SCRIPT_CHUNKS, NWNX_OPTIMIZATIONS_CACHE_DEBUGGER_INSTANCES, NWNX_OPTIMIZATIONS_CACHE_SCRIPTS, NWNX_OPTIMIZATIONS_GET_OBJECT_BY_TAG
- Player (blob b8b92750b46fc3d484d3d23e538d2c7fe3c32f72): NWNX_ON_CLIENT_CONNECT_AFTER
- Profiler (blob 5278789b3c8abe7d2471decf242039cea0ff4be1): NWNX_PROFILER_ENABLE_OVERHEAD_COMPENSATION, NWNX_PROFILER_OVERHEAD_COMPENSATION_FORCE, NWNX_PROFILER_OVERHEAD_COMPENSATION_RUNS, NWNX_PROFILER_OVERHEAD_COMPENSATION_RECALIBRATE, NWNX_PROFILER_OVERHEAD_COMPENSATION_RECALIBRATION_PERIOD, NWNX_PROFILER_ENABLE_AI_MASTER_UPDATES, NWNX_PROFILER_AI_MASTER_UPDATES_OVERKILL, NWNX_PROFILER_ENABLE_MAIN_LOOP, NWNX_PROFILER_ENABLE_NET_LAYER, NWNX_PROFILER_ENABLE_NET_MESSAGES, NWNX_PROFILER_ENABLE_OBJECT_AI_UPDATES, NWNX_PROFILER_ENABLE_OBJECT_EVENT_HANDLERS, NWNX_PROFILER_ENABLE_PATHING, NWNX_PROFILER_ENABLE_PATHING_OUTCOMES, NWNX_PROFILER_PATHING_OUTCOMES_INTERVAL, NWNX_PROFILER_PATHING_LOG_SLOW_MS, NWNX_PROFILER_PATHING_LOG_FAILED, NWNX_PROFILER_PATHING_LOG_FAILED_MIN_AI_LEVEL, NWNX_PROFILER_PATHING_LOG_INTERVAL, NWNX_PROFILER_ENABLE_SCRIPTS, NWNX_PROFILER_SCRIPTS_AREA_TIMINGS, NWNX_PROFILER_SCRIPTS_TYPE_TIMINGS, NWNX_PROFILER_ENABLE_TICKRATE
- Race (blob 1a530682c8b37e6e852524ce863a5ee277474edf): NWNX_RACE_SHOW_EFFECT_ICON, NWNX_RACE_MODIFIER_RACE, NWNX_RACE_MODIFIER_DMGRESIST, NWNX_RACE_MODIFIER_SPELLIMMUNITY, NWNX_RACE_MODIFIER_SKILL, NWNX_RACE_MODIFIER_FEATUSAGE, NWNX_RACE_MODIFIER_SAVE, NWNX_RACE_MODIFIER_AB, NWNX_RACE_MODIFIER_ABVSRACE, NWNX_RACE_MODIFIER_AC, NWNX_RACE_MODIFIER_ACVSRACE, NWNX_RACE_MODIFIER_CONCEALMENT, NWNX_RACE_MODIFIER_DMGREDUCTION, NWNX_RACE_MODIFIER_DMGIMMUNITY, NWNX_RACE_MODIFIER_FEAT, NWNX_RACE_MODIFIER_IMMUNITY, NWNX_RACE_MODIFIER_INITIATIVE, NWNX_RACE_MODIFIER_MOVEMENTSPEED, NWNX_RACE_MODIFIER_REGENERATION, NWNX_RACE_MODIFIER_SAVEVSRACE, NWNX_RACE_MODIFIER_SAVEVSTYPE, NWNX_RACE_MODIFIER_SRCHARGEN, NWNX_RACE_MODIFIER_SRINCLEVEL
- Redis (blob 2d24ae1d0778af161864e48808e4c6ca6fdc2ce5): NWNX_REDIS_HOST, NWNX_REDIS_PORT, NWNX_REDIS_PUBSUB_SCRIPT, NWNX_REDIS_PUBSUB_CHANNELS
- Rename (blob 78e6111f72fcf4ba1a32505fcace424505a79006): NWNX_RENAME_ON_MODULE_CHAR_LIST, NWNX_RENAME_ON_PLAYER_LIST, NWNX_RENAME_ALLOW_DM, NWNX_RENAME_ANONYMOUS_NAME, NWNX_RENAME_PLAYERNAME_ANONYMOUS, NWNX_RENAME_OVERWRITE_DISPLAY_NAME, NWNX_RENAME_PLAYERNAME_OBFUSCATE, NWNX_RENAME_PLAYERNAME_DEFAULT
- Resources (blob 7da082582563f8795466fab7fe4bbc7066173d1c): NWNX_RESOURCES_USE_NWSYNC, NWNX_RESOURCES_USE_CUSTOM_HAK_LIST, NWNX_RESOURCES_USE_CUSTOM_TLK, NWNX_RESOURCES_THREADWATCHDOG_GRACE, NWNX_RESOURCES_NWSYNC_HOST, NWNX_RESOURCES_NWSYNC_MANIFEST, NWNX_RESOURCES_CUSTOM_HAK_LIST, NWNX_RESOURCES_CUSTOM_TLK
- Reveal (blob 9910b784e3a1cefeebced9f700fcbe1c87225ab9): No uppercase prefixed identifier in README.
- Ruby (blob 49ff6e2d169038202d4d12b93ddab8358e8b926b): No uppercase prefixed identifier in README.
- ServerLogRedirector (blob aa66876a5ac8ca068cea83a6c494567a2e278fb0): No uppercase prefixed identifier in README.
- SkillRanks (blob 5a422844946b8518706410c3328c1cb3efbaecfd): NWNX_SKILLRANKS_KEY_ABILITY_INTELLIGENCE, NWNX_SKILLRANKS_KEY_ABILITY_WISDOM, NWNX_SKILLRANKS_KEY_ABILITY_CALC_MAX
- SQL (blob 821612d0c0afbfa1b217b12adb79d440f9111196): NWNX_SQL_TYPE, NWNX_SQL_HOST, NWNX_SQL_PORT, NWNX_SQL_USERNAME, NWNX_SQL_PASSWORD, NWNX_SQL_DATABASE, NWNX_SQL_QUERY_METRICS, NWNX_SQL_QUERY_METRICS_ID_AS_FIELD, NWNX_SQL_USE_UTF8, NWNX_SQL_CHARACTER_SET
- SWIG (blob b7a3b0e826dc5d1a02d6ad7308b907ae44f1516a): No uppercase prefixed identifier in README.
- ThreadWatchdog (blob 2c974ecd354c5c9f439bfa01c643e3da93336531): NWNX_THREADWATCHDOG_PERIOD, NWNX_THREADWATCHDOG_KILL_THRESHOLD
- Tileset (blob 432b09913d588bf182f7e2fabc799cdd33080ca3): No uppercase prefixed identifier in README.
- Tracking (blob b44a254fa7ccc6ac9fdfdcf778db9d756502c09e): No uppercase prefixed identifier in README.
- Tweaks (blob 34e6868770aa822c5581483ca9c9e6192126da3e): NWNX_TWEAKS_HIDE_CLASSES_ON_CHAR_LIST, NWNX_TWEAKS_PLAYER_DYING_HP_LIMIT, NWNX_TWEAKS_DISABLE_PAUSE, NWNX_TWEAKS_DISABLE_QUICKSAVE, NWNX_TWEAKS_COMPARE_VARIABLES_WHEN_MERGING, NWNX_TWEAKS_PARRY_ALL_ATTACKS, NWNX_TWEAKS_SNEAK_ATTACK_IGNORE_CRIT_IMMUNITY, NWNX_TWEAKS_PRESERVE_DEPLETED_ITEMS, NWNX_TWEAKS_HIDE_PLAYERS_ON_CHAR_LIST, NWNX_TWEAKS_DISABLE_MONK_ABILITIES_WHEN_POLYMORPHED, NWNX_TWEAKS_STRINGTOINT_BASE_TO_AUTO, NWNX_TWEAKS_DEAD_CREATURES_TRIGGER_ON_AREA_EXIT, NWNX_TWEAKS_PRESERVE_ACTIONS_ON_DM_POSSESS, NWNX_TWEAKS_FIX_GREATER_SANCTUARY_BUG, NWNX_TWEAKS_FAST_ITEM_REPOSITORY_FIND_POSITION, NWNX_TWEAKS_FIX_SKILL_CHECK_DISPLAY, NWNX_TWEAKS_ITEM_CHARGES_COST_MODE, NWNX_TWEAKS_FIX_DISPEL_EFFECT_LEVELS, NWNX_TWEAKS_ADD_PRESTIGECLASS_CASTER_LEVELS, NWNX_TWEAKS_FIX_UNLIMITED_POTIONS_BUG, NWNX_TWEAKS_UNHARDCODE_SHIELDS, NWNX_TWEAKS_BLOCK_DM_SPAWNITEM, NWNX_TWEAKS_FIX_ARMOR_DEX_BONUS_UNDER_ONE, NWNX_TWEAKS_CLEAR_SPELL_EFFECTS_ON_TURDS, NWNX_TWEAKS_ALWAYS_RETURN_FULL_DEX_STAT, NWNX_TWEAKS_DISPLAY_NUM_ATTACKS_OVERRIDE_IN_CHARACTER_SHEET, NWNX_TWEAKS_TURD_BY_CDKEY, NWNX_TWEAKS_LANGUAGE_OVERRIDE, NWNX_TWEAKS_SEND_TLK_OVERRIDE_BEFORE_CHARGEN, NWNX_TWEAKS_RETAIN_LOCAL_VARIABLES_ON_ITEM_SPLIT, NWNX_TWEAKS_PREVENT_ATTACK_BONUS_BYPASSING_REDUCTION, NWNX_TWEAKS_MATERIAL_NAME_NULL_IS_ALL, NWNX_TWEAKS_HIDE_HARDCODED_ITEM_VFX, NWNX_TWEAKS_CANUSEITEM_CHECK_ILR_FOR_HENCHMEN, NWNX_TWEAKS_FIX_TRIGGER_ENTER_DETECTION, NWNX_TWEAKS_FIX_TRIGGER_POINT_TEST, NWNX_TWEAKS_FIX_TAKE_GOLD_NO_CALLER_CRASH, NWNX_TWEAKS_FIX_GRID_SEARCH_OUT_OF_BOUNDS, NWNX_TWEAKS_UNCAP_DAMAGE_RESISTANCE_DAMAGE_FLAGS, NWNX_TWEAKS_RANGED_WEAPONS_USE_ON_HIT_EFFECT_ITEM_PROPERTIES, NWNX_TWEAKS_RANGED_WEAPONS_USE_ON_HIT_CAST_SPELL_ITEM_PROPERTIES, NWNX_TWEAKS_CAST_ALL_ON_HIT_CAST_SPELL_ITEM_PROPERTIES, NWNX_TWEAKS_SETAREA_CALLS_SETPOSITION, NWNX_ON_MATERIALCHANGE_, NWNX_ON_CREATURE_TILE_CHANGE_, NWNX_TWEAKS_FIRE_EQUIP_EVENTS_FOR_ALL_CREATURES, NWNX_TWEAKS_DONT_DELAY_EQUIP_EVENT, NWNX_TWEAKS_CUTSCENE_MODE_NO_TURD, NWNX_TWEAKS_CAN_USE_ITEMS_WHILE_POLYMORPHED, NWNX_TWEAKS_RESIST_ENERGY_STACKS_WITH_EPIC_ENERGY_RESISTANCE, NWNX_TWEAKS_UNHARDCODE_SPECIAL_ABILITY_TARGET_TYPE, NWNX_TWEAKS_CHARLIST_SORT_BY_LAST_PLAYED_DATE, NWNX_TWEAKS_CHARLIST_SORT_BY_LAST_PLAYED_DATE_NUM_CHARS, NWNX_TWEAKS_FIX_NUI_EVENT_CRASH, NWNX_TWEAKS_FIX_SPLIT_ITEM_IN_FOREIGN_CONTAINER, NWNX_ON_ITEM_SPLIT_, NWNX_TWEAKS_FIX_STALE_ITEMS_IN_ITEM_REPOSITORY, NWNX_TWEAKS_FIX_ITEM_NULLPTR_IN_CITEMREPOSITORY, NWNX_TWEAKS_FIX_INVENTORY_PANEL_OWNER_CRASH, NWNX_TWEAKS_FIX_AOE_JUMP_WITHOUT_AREA_CRASH
- Util (blob fd217dca7b146d92eee309da8d414443a14e0a50): NWNX_UTIL_PRE_MODULE_START_SCRIPT, NWNX_UTIL_PRE_MODULE_START_SCRIPT_CHUNK
- Visibility (blob 8839d3682ccc0030a3df8b64c77b40f3838daaac): No uppercase prefixed identifier in README.
- Watchcat (blob a584a2cf38a69d99e89d323f16b62a4f6337466b): NWNX_WATCHCAT_WARMUP_MSEC, NWNX_WATCHCAT_STALL_MSEC, NWNX_WATCHCAT_STALL_SAMPLE_RATE_MSEC, NWNX_WATCHCAT_KILL_MSEC, NWNX_WATCHCAT_TEST_MODE
- Weapon (blob a22887e3a76454b1df2926e5896df00b6e0437c1): No uppercase prefixed identifier in README.
- WebHook (blob 70553fad45ec409b70aeb599ad284cb9dcab1e81): NWNX_WEBHOOK_DEVELOPER_CHANNEL, NWNX_ON_WEBHOOK_FAILED, NWNX_ON_LEVEL_UP_AFTER, NWNX_WEBHOOK_PUBLIC_CHANNEL

## Declaration-name index

43 non-test NSS files fetched at the pinned commit. 889 unique matched declaration names (regex for line-start return types void/int/float/string/object/vector/location/effect/itemproperty/talent/action/event/json/sqlquery/struct and names beginning NWNX_, ending in semicolon; excludes conventional _t and _t-number files). This is a reproducible source inventory, not proof that every callable runtime function was matched: macros, definitions without declarations, dynamically generated or other-language bindings and syntax variations may be missed, and matches in comments are possible. Zero-match helper files remain listed. No function execution was attempted. Refer to the exact source for signatures, preconditions, bodies and permissions. The majority are module development APIs, not routine server-management actions.

### Plugins/Administration/NWScript/nwnx_admin.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Administration/NWScript/nwnx_admin.nss); blob 3fbeb53084d634f0b188ec923ecf7774ffab16ca; 30 matches.

- NWNX_Administration_GetPlayerPassword
- NWNX_Administration_SetPlayerPassword
- NWNX_Administration_ClearPlayerPassword
- NWNX_Administration_GetDMPassword
- NWNX_Administration_SetDMPassword
- NWNX_Administration_ShutdownServer
- NWNX_Administration_DeletePlayerCharacter
- NWNX_Administration_AddBannedIP
- NWNX_Administration_RemoveBannedIP
- NWNX_Administration_AddBannedCDKey
- NWNX_Administration_RemoveBannedCDKey
- NWNX_Administration_AddBannedPlayerName
- NWNX_Administration_RemoveBannedPlayerName
- NWNX_Administration_GetBannedList
- NWNX_Administration_SetModuleName
- NWNX_Administration_SetServerName
- NWNX_Administration_GetServerName
- NWNX_Administration_GetPlayOption
- NWNX_Administration_SetPlayOption
- NWNX_Administration_DeleteTURD
- NWNX_Administration_GetDebugValue
- NWNX_Administration_SetDebugValue
- NWNX_Administration_ReloadRules
- NWNX_Administration_GetMinLevel
- NWNX_Administration_SetMinLevel
- NWNX_Administration_GetMaxLevel
- NWNX_Administration_SetMaxLevel
- NWNX_Administration_GetNWSyncAdvertHash
- NWNX_Administration_GetNWSyncAdvertUrl
- NWNX_Administration_SetNWSyncAdvert

### Plugins/Appearance/NWScript/nwnx_appearance.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Appearance/NWScript/nwnx_appearance.nss); blob 4c85eb14ebfa75f8eef1e414f0035abec22af27b; 2 matches.

- NWNX_Appearance_SetOverride
- NWNX_Appearance_GetOverride

### Plugins/Area/NWScript/nwnx_area.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Area/NWScript/nwnx_area.nss); blob ee261ad518362da6b85aba0a99667875dc13822a; 47 matches.

- NWNX_Area_GetNumberOfPlayersInArea
- NWNX_Area_GetLastEntered
- NWNX_Area_GetLastLeft
- NWNX_Area_GetPVPSetting
- NWNX_Area_SetPVPSetting
- NWNX_Area_GetAreaSpotModifier
- NWNX_Area_SetAreaSpotModifier
- NWNX_Area_GetAreaListenModifier
- NWNX_Area_SetAreaListenModifier
- NWNX_Area_GetNoRestingAllowed
- NWNX_Area_SetNoRestingAllowed
- NWNX_Area_GetWindPower
- NWNX_Area_SetWindPower
- NWNX_Area_GetWeatherChance
- NWNX_Area_SetWeatherChance
- NWNX_Area_GetFogClipDistance
- NWNX_Area_SetFogClipDistance
- NWNX_Area_GetShadowOpacity
- NWNX_Area_SetShadowOpacity
- NWNX_Area_GetDayNightCycle
- NWNX_Area_SetDayNightCycle
- NWNX_Area_GetSunMoonColors
- NWNX_Area_SetSunMoonColors
- NWNX_Area_CreateTransition
- NWNX_Area_GetTileAnimationLoop
- NWNX_Area_SetTileAnimationLoop
- NWNX_Area_GetTileModelResRef
- NWNX_Area_TestDirectLine
- NWNX_Area_GetMusicIsPlaying
- NWNX_Area_CreateGenericTrigger
- NWNX_Area_AddObjectToExclusionList
- NWNX_Area_RemoveObjectFromExclusionList
- NWNX_Area_ExportGIT
- NWNX_Area_GetTileInfo
- NWNX_Area_ExportARE
- NWNX_Area_GetAmbientSoundDay
- NWNX_Area_GetAmbientSoundNight
- NWNX_Area_GetAmbientSoundDayVolume
- NWNX_Area_GetAmbientSoundNightVolume
- NWNX_Area_CreateSoundObject
- NWNX_Area_RotateArea
- NWNX_Area_GetTileInfoByTileIndex
- NWNX_Area_GetPathExists
- NWNX_Area_GetAreaFlags
- NWNX_Area_SetAreaFlags
- NWNX_Area_GetAreaWind
- NWNX_Area_SetDefaultObjectUiDiscoveryMask

### Plugins/Chat/NWScript/nwnx_chat.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Chat/NWScript/nwnx_chat.nss); blob 538fb2b84def92c900181acefe676fb87466ac01; 9 matches.

- NWNX_Chat_SendMessage
- NWNX_Chat_RegisterChatScript
- NWNX_Chat_SkipMessage
- NWNX_Chat_GetChannel
- NWNX_Chat_GetMessage
- NWNX_Chat_GetSender
- NWNX_Chat_GetTarget
- NWNX_Chat_SetChatHearingDistance
- NWNX_Chat_GetChatHearingDistance

### Plugins/Creature/NWScript/nwnx_creature.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Creature/NWScript/nwnx_creature.nss); blob 77db76846ee3fb768be710a38e604c915f2f6883; 159 matches.

- NWNX_Creature_AddFeat
- NWNX_Creature_AddFeatByLevel
- NWNX_Creature_RemoveFeat
- NWNX_Creature_RemoveFeatByLevel
- NWNX_Creature_GetKnowsFeat
- NWNX_Creature_GetFeatCountByLevel
- NWNX_Creature_GetFeatByLevel
- NWNX_Creature_GetFeatGrantLevel
- NWNX_Creature_GetFeatCount
- NWNX_Creature_GetFeatByIndex
- NWNX_Creature_GetMeetsFeatRequirements
- NWNX_Creature_GetSpecialAbilityCount
- NWNX_Creature_GetSpecialAbility
- NWNX_Creature_AddSpecialAbility
- NWNX_Creature_RemoveSpecialAbility
- NWNX_Creature_SetSpecialAbility
- NWNX_Creature_GetClassByLevel
- NWNX_Creature_SetBaseAC
- NWNX_Creature_GetBaseAC
- NWNX_Creature_SetBaseACPolymorph
- NWNX_Creature_GetBaseACPolymorph
- NWNX_Creature_SetRawAbilityScore
- NWNX_Creature_GetRawAbilityScore
- NWNX_Creature_ModifyRawAbilityScore
- NWNX_Creature_GetPrePolymorphAbilityScore
- NWNX_Creature_GetRemainingSpellSlots
- NWNX_Creature_SetRemainingSpellSlots
- NWNX_Creature_GetMaxSpellSlots
- NWNX_Creature_AddKnownSpell
- NWNX_Creature_RemoveKnownSpell
- NWNX_Creature_GetMaxHitPointsByLevel
- NWNX_Creature_SetMaxHitPointsByLevel
- NWNX_Creature_SetMovementRate
- NWNX_Creature_GetMovementRateFactor
- NWNX_Creature_SetMovementRateFactor
- NWNX_Creature_GetMovementRateFactorCap
- NWNX_Creature_SetMovementRateFactorCap
- NWNX_Creature_GetMovementRateFactorModifier
- NWNX_Creature_SetMovementRateFactorModifier
- NWNX_Creature_GetMovementType
- NWNX_Creature_SetWalkRateCap
- NWNX_Creature_SetAlignmentGoodEvil
- NWNX_Creature_SetAlignmentLawChaos
- NWNX_Creature_SetSkillRank
- NWNX_Creature_GetSkillRankByLevel
- NWNX_Creature_SetSkillRankByLevel
- NWNX_Creature_SetClassByPosition
- NWNX_Creature_SetLevelByPosition
- NWNX_Creature_SetBaseAttackBonus
- NWNX_Creature_GetAttacksPerRound
- NWNX_Creature_RestoreFeats
- NWNX_Creature_RestoreSpecialAbilities
- NWNX_Creature_RestoreItems
- NWNX_Creature_SetSize
- NWNX_Creature_GetSkillPointsRemaining
- NWNX_Creature_SetSkillPointsRemaining
- NWNX_Creature_GetSkillPointsRemainingByLevel
- NWNX_Creature_SetSkillPointsRemainingByLevel
- NWNX_Creature_SetRacialType
- NWNX_Creature_SetGold
- NWNX_Creature_SetCorpseDecayTime
- NWNX_Creature_GetBaseSavingThrow
- NWNX_Creature_SetBaseSavingThrow
- NWNX_Creature_LevelUp
- NWNX_Creature_LevelDown
- NWNX_Creature_SetChallengeRating
- NWNX_Creature_GetAttackBonus
- NWNX_Creature_GetHighestLevelOfFeat
- NWNX_Creature_GetFeatRemainingUses
- NWNX_Creature_GetFeatTotalUses
- NWNX_Creature_SetFeatRemainingUses
- NWNX_Creature_GetTotalEffectBonus
- NWNX_Creature_SetOriginalName
- NWNX_Creature_GetOriginalName
- NWNX_Creature_SetSpellResistance
- NWNX_Creature_SetAnimalCompanionCreatureType
- NWNX_Creature_SetFamiliarCreatureType
- NWNX_Creature_SetAnimalCompanionName
- NWNX_Creature_SetFamiliarName
- NWNX_Creature_GetDisarmable
- NWNX_Creature_SetDisarmable
- NWNX_Creature_SetDomain
- NWNX_Creature_SetSpecialization
- NWNX_Creature_SetFaction
- NWNX_Creature_GetFaction
- NWNX_Creature_GetFlatFooted
- NWNX_Creature_SerializeQuickbar
- NWNX_Creature_DeserializeQuickbar
- NWNX_Creature_SetCasterLevelModifier
- NWNX_Creature_GetCasterLevelModifier
- NWNX_Creature_SetCasterLevelOverride
- NWNX_Creature_GetCasterLevelOverride
- NWNX_Creature_JumpToLimbo
- NWNX_Creature_SetCriticalMultiplierModifier
- NWNX_Creature_GetCriticalMultiplierModifier
- NWNX_Creature_SetCriticalMultiplierOverride
- NWNX_Creature_GetCriticalMultiplierOverride
- NWNX_Creature_SetCriticalRangeModifier
- NWNX_Creature_GetCriticalRangeModifier
- NWNX_Creature_SetCriticalRangeOverride
- NWNX_Creature_GetCriticalRangeOverride
- NWNX_Creature_AddAssociate
- NWNX_Creature_OverrideDamageLevel
- NWNX_Creature_SetEncounter
- NWNX_Creature_GetEncounter
- NWNX_Creature_GetIsBartering
- NWNX_Creature_SetLastItemCasterLevel
- NWNX_Creature_GetLastItemCasterLevel
- NWNX_Creature_GetArmorClassVersus
- NWNX_Creature_GetWalkAnimation
- NWNX_Creature_SetWalkAnimation
- NWNX_Creature_SetAttackRollOverride
- NWNX_Creature_SetParryAllAttacks
- NWNX_Creature_GetNoPermanentDeath
- NWNX_Creature_SetNoPermanentDeath
- NWNX_Creature_ComputeSafeLocation
- NWNX_Creature_DoPerceptionUpdateOnCreature
- NWNX_Creature_GetPersonalSpace
- NWNX_Creature_SetPersonalSpace
- NWNX_Creature_GetCreaturePersonalSpace
- NWNX_Creature_SetCreaturePersonalSpace
- NWNX_Creature_GetHeight
- NWNX_Creature_SetHeight
- NWNX_Creature_GetHitDistance
- NWNX_Creature_SetHitDistance
- NWNX_Creature_GetPreferredAttackDistance
- NWNX_Creature_SetPreferredAttackDistance
- NWNX_Creature_GetArmorCheckPenalty
- NWNX_Creature_GetShieldCheckPenalty
- NWNX_Creature_SetBypassEffectImmunity
- NWNX_Creature_GetBypassEffectImmunity
- NWNX_Creature_SetLastKiller
- NWNX_Creature_DoItemCastSpell
- NWNX_Creature_RunEquip
- NWNX_Creature_RunUnequip
- NWNX_Creature_OverrideRangedProjectileVFX
- NWNX_Creature_SetInitiativeModifier
- NWNX_Creature_GetInitiativeModifier
- NWNX_Creature_GetBodyBag
- NWNX_Creature_AddCastSpellActions
- NWNX_Creature_GetIsFlanking
- NWNX_Creature_DecrementRemainingSpellSlots
- NWNX_Creature_IncrementRemainingSpellSlots
- NWNX_Creature_GetMaximumBonusAttacks
- NWNX_Creature_SetMaximumBonusAttacks
- NWNX_Creature_DoCleaveAttack
- NWNX_Creature_GetLockOrientationToObject
- NWNX_Creature_SetLockOrientationToObject
- NWNX_Creature_BroadcastAttackOfOpportunity
- NWNX_Creature_GetMaxSellToStorePriceOverride
- NWNX_Creature_SetMaxSellToStorePriceOverride
- NWNX_Creature_GetAbilityIncreaseByLevel
- NWNX_Creature_SetAbilityIncreaseByLevel
- NWNX_Creature_GetMaxAttackRange
- NWNX_Creature_GetMulticlassLimit
- NWNX_Creature_SetMulticlassLimit
- NWNX_Creature_GetNumberOfBonusSpells
- NWNX_Creature_ModifyNumberBonusSpells
- NWNX_Creature_SetItemVisibleWhileCasting

### Plugins/Damage/NWScript/nwnx_damage.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Damage/NWScript/nwnx_damage.nss); blob a8bdc04819af0a683d5c0641b24eaea65d79de33; 7 matches.

- NWNX_Damage_SetDamageEventScript
- NWNX_Damage_GetDamageEventData
- NWNX_Damage_SetDamageEventData
- NWNX_Damage_SetAttackEventScript
- NWNX_Damage_GetAttackEventData
- NWNX_Damage_SetAttackEventData
- NWNX_Damage_DealDamage

### Plugins/Dialog/NWScript/nwnx_dialog.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Dialog/NWScript/nwnx_dialog.nss); blob f270c5ccc7af00755f780f71da83517567840448; 7 matches.

- NWNX_Dialog_GetCurrentNodeType
- NWNX_Dialog_GetCurrentScriptType
- NWNX_Dialog_GetCurrentNodeID
- NWNX_Dialog_GetCurrentNodeIndex
- NWNX_Dialog_GetCurrentNodeText
- NWNX_Dialog_SetCurrentNodeText
- NWNX_Dialog_End

### Plugins/Effect/NWScript/nwnx_effect.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Effect/NWScript/nwnx_effect.nss); blob 566b0b6394f29f5d35d8ed03cf9d74ee55e2e788; 12 matches.

- NWNX_Effect_UnpackEffect
- NWNX_Effect_PackEffect
- NWNX_Effect_ReplaceEffect
- NWNX_Effect_GetTrueEffectCount
- NWNX_Effect_GetTrueEffect
- NWNX_Effect_ReplaceEffectByIndex
- NWNX_Effect_RemoveEffectById
- NWNX_Effect_Apply
- NWNX_Effect_SetEffectCreator
- NWNX_Effect_GetIsEffectValid
- NWNX_Effect_GetAppliedEffectCount
- NWNX_Effect_GetAppliedEffect

### Plugins/ELC/NWScript/nwnx_elc.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/ELC/NWScript/nwnx_elc.nss); blob 57bb7fbf141d4bdb989bd99b66ea369a24e68c1b; 12 matches.

- NWNX_ELC_SetELCScript
- NWNX_ELC_EnableCustomELCCheck
- NWNX_ELC_SkipValidationFailure
- NWNX_ELC_GetValidationFailureType
- NWNX_ELC_GetValidationFailureSubType
- NWNX_ELC_GetValidationFailureMessageStrRef
- NWNX_ELC_SetValidationFailureMessageStrRef
- NWNX_ELC_GetValidationFailureItem
- NWNX_ELC_GetValidationFailureLevel
- NWNX_ELC_GetValidationFailureSkillID
- NWNX_ELC_GetValidationFailureFeatID
- NWNX_ELC_GetValidationFailureSpellID

### Plugins/Encounter/NWScript/nwnx_encounter.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Encounter/NWScript/nwnx_encounter.nss); blob 76261844a61e39dfbba21cefb7b3452faa00d7db; 22 matches.

- NWNX_Encounter_Destroy
- NWNX_Encounter_GetNumberOfCreaturesInEncounterList
- NWNX_Encounter_SetNumberOfCreaturesInEncounterList
- NWNX_Encounter_GetEncounterCreatureByIndex
- NWNX_Encounter_SetEncounterCreatureByIndex
- NWNX_Encounter_GetFactionId
- NWNX_Encounter_SetFactionId
- NWNX_Encounter_GetPlayerTriggeredOnly
- NWNX_Encounter_SetPlayerTriggeredOnly
- NWNX_Encounter_GetCanReset
- NWNX_Encounter_SetCanReset
- NWNX_Encounter_GetResetTime
- NWNX_Encounter_SetResetTime
- NWNX_Encounter_GetNumberOfSpawnPoints
- NWNX_Encounter_GetSpawnPointByIndex
- NWNX_Encounter_GetMinNumSpawned
- NWNX_Encounter_GetMaxNumSpawned
- NWNX_Encounter_SetMinNumSpawned
- NWNX_Encounter_SetMaxNumSpawned
- NWNX_Encounter_GetCurrentNumSpawned
- NWNX_Encounter_GetGeometry
- NWNX_Encounter_SetGeometry

### Plugins/Events/NWScript/nwnx_events.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Events/NWScript/nwnx_events.nss); blob 7aa1428f03175109d0e2872ef31395e180185a61; 20 matches.

- NWNX_Events_SubscribeEvent
- NWNX_Events_UnsubscribeEvent
- NWNX_Events_UnsubscribeAllStartingWith
- NWNX_Events_SubscribeEventScriptChunk
- NWNX_Events_UnsubscribeEventScriptChunk
- NWNX_Events_PushEventData
- NWNX_Events_SignalEvent
- NWNX_Events_GetEventData
- NWNX_Events_PeekEventData
- NWNX_Events_SkipEvent
- NWNX_Events_SetEventResult
- NWNX_Events_GetCurrentEvent
- NWNX_Events_ToggleDispatchListMode
- NWNX_Events_AddObjectToDispatchList
- NWNX_Events_RemoveObjectFromDispatchList
- NWNX_Events_RemoveObjectFromAllDispatchLists
- NWNX_Events_ToggleIDWhitelist
- NWNX_Events_AddIDToWhitelist
- NWNX_Events_RemoveIDFromWhitelist
- NWNX_Events_GetNumSubscribers

### Plugins/Feat/NWScript/nwnx_feat_2da.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Feat/NWScript/nwnx_feat_2da.nss); blob 82f0ead2f624cde7282020ca06974c23c6ca2d40; 2 matches.

- NWNX_Feat_GetModifierConstant
- NWNX_Feat_LoadFeatModifiers

### Plugins/Feat/NWScript/nwnx_feat.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Feat/NWScript/nwnx_feat.nss); blob 8b9468ea89e803f980263c4c9043b088d28428c0; 1 matches.

- NWNX_Feat_SetFeatModifier

### Plugins/Feedback/NWScript/nwnx_feedback.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Feedback/NWScript/nwnx_feedback.nss); blob 3fa6f1149ad1d2a5292ee417aebf3b04011b6962; 8 matches.

- NWNX_Feedback_GetFeedbackMessageHidden
- NWNX_Feedback_SetFeedbackMessageHidden
- NWNX_Feedback_GetCombatLogMessageHidden
- NWNX_Feedback_SetCombatLogMessageHidden
- NWNX_Feedback_GetJournalUpdatedMessageHidden
- NWNX_Feedback_SetJournalUpdatedMessageHidden
- NWNX_Feedback_SetFeedbackMessageMode
- NWNX_Feedback_SetCombatLogMessageMode

### Plugins/HTTPClient/NWScript/nwnx_httpclient.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/HTTPClient/NWScript/nwnx_httpclient.nss); blob 9e87870e6c820dc4b781e42ad5f5b96981286a99; 2 matches.

- NWNX_HTTPClient_SendRequest
- NWNX_HTTPClient_GetRequest

### Plugins/Item/NWScript/nwnx_item.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Item/NWScript/nwnx_item.nss); blob 3c510a741606a69aa09d4640666d42f65840b5c2; 18 matches.

- NWNX_Item_SetWeight
- NWNX_Item_SetBaseGoldPieceValue
- NWNX_Item_SetAddGoldPieceValue
- NWNX_Item_GetBaseGoldPieceValue
- NWNX_Item_GetAddGoldPieceValue
- NWNX_Item_SetBaseItemType
- NWNX_Item_SetItemAppearance
- NWNX_Item_RefreshInventoryWindow
- NWNX_Item_RefreshWieldedItems
- NWNX_Item_GetEntireItemAppearance
- NWNX_Item_RestoreItemAppearance
- NWNX_Item_GetBaseArmorClass
- NWNX_Item_GetMinEquipLevel
- NWNX_Item_MoveTo
- NWNX_Item_SetMinEquipLevelModifier
- NWNX_Item_GetMinEquipLevelModifier
- NWNX_Item_SetMinEquipLevelOverride
- NWNX_Item_GetMinEquipLevelOverride

### Plugins/ItemAppearance/NWScript/nwnx_itemapp.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/ItemAppearance/NWScript/nwnx_itemapp.nss); blob 8f9fdb69f39fefd00c46dc1739975e3808dbebcc; 11 matches.

- NWNX_ItemAppearance_CacheAppearances
- NWNX_ItemAppearance_BlacklistAppearance
- NWNX_ItemAppearance_SyncAppearance
- NWNX_ItemAppearance_GetRandomAppearance
- NWNX_ItemAppearance_GetRandomWeaponAppearance
- NWNX_ItemAppearance_GetNextWeaponAppearance
- NWNX_ItemAppearance_GetPreviousWeaponAppearance
- NWNX_ItemAppearance_GetNextAppearance
- NWNX_ItemAppearance_GetPreviousAppearance
- NWNX_ItemAppearance_GetNextColor
- NWNX_ItemAppearance_GetPreviousColor

### Plugins/ItemProperty/NWScript/nwnx_itemprop.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/ItemProperty/NWScript/nwnx_itemprop.nss); blob d956add08c96a3da268fbf5ec1b9e3aa8b5f8f7a; 3 matches.

- NWNX_ItemProperty_UnpackIP
- NWNX_ItemProperty_PackIP
- NWNX_ItemProperty_GetActiveProperty

### Plugins/NoStack/NWScript/nwnx_nostack.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/NoStack/NWScript/nwnx_nostack.nss); blob 159214f996af1ff9ca7f108a573df92961af29a5; 1 matches.

- NWNX_NoStack_SetSpellBonusType

### Plugins/NWSQLiteExtensions/NWScript/nwnx_nwsqliteext.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/NWSQLiteExtensions/NWScript/nwnx_nwsqliteext.nss); blob 953a863ad00a9cbd033a5c8ffba4f3db413c1b94; 1 matches.

- NWNX_NWSQLiteExtensions_CreateVirtual2DATable

### Plugins/Object/NWScript/nwnx_object.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Object/NWScript/nwnx_object.nss); blob dded52c3ddb4a2a328843b427d06bb17205d4335; 65 matches.

- NWNX_Object_GetLocalVariableCount
- NWNX_Object_GetLocalVariable
- NWNX_Object_GetLocalVariables
- NWNX_Object_SetPosition
- NWNX_Object_GetCurrentHitPoints
- NWNX_Object_SetCurrentHitPoints
- NWNX_Object_SetMaxHitPoints
- NWNX_Object_Serialize
- NWNX_Object_Deserialize
- NWNX_Object_GetDialogResref
- NWNX_Object_SetDialogResref
- NWNX_Object_SetAppearance
- NWNX_Object_GetAppearance
- NWNX_Object_GetHasVisualEffect
- NWNX_Object_GetDamageImmunity
- NWNX_Object_AddToArea
- NWNX_Object_GetPlaceableIsStatic
- NWNX_Object_SetPlaceableIsStatic
- NWNX_Object_GetAutoRemoveKey
- NWNX_Object_SetAutoRemoveKey
- NWNX_Object_GetTriggerGeometry
- NWNX_Object_SetTriggerGeometry
- NWNX_Object_Export
- NWNX_Object_GetInt
- NWNX_Object_SetInt
- NWNX_Object_DeleteInt
- NWNX_Object_GetString
- NWNX_Object_SetString
- NWNX_Object_DeleteString
- NWNX_Object_GetFloat
- NWNX_Object_SetFloat
- NWNX_Object_DeleteFloat
- NWNX_Object_DeleteVarRegex
- NWNX_Object_GetPositionIsInTrigger
- NWNX_Object_GetInternalObjectType
- NWNX_Object_AcquireItem
- NWNX_Object_ClearSpellEffectsOnOthers
- NWNX_Object_PeekUUID
- NWNX_Object_GetDoorHasVisibleModel
- NWNX_Object_GetIsDestroyable
- NWNX_Object_DoSpellImmunity
- NWNX_Object_DoSpellLevelAbsorption
- NWNX_Object_SetHasInventory
- NWNX_Object_GetCurrentAnimation
- NWNX_Object_GetAILevel
- NWNX_Object_SetAILevel
- NWNX_Object_GetMapNote
- NWNX_Object_SetMapNote
- NWNX_Object_GetLastSpellCastFeat
- NWNX_Object_SetLastTriggered
- NWNX_Object_GetAoEObjectDurationRemaining
- NWNX_Object_SetConversationPrivate
- NWNX_Object_SetAoEObjectRadius
- NWNX_Object_GetAoEObjectRadius
- NWNX_Object_GetLastSpellCastSpontaneous
- NWNX_Object_GetLastSpellCastDomainLevel
- NWNX_Object_ForceAssignUUID
- NWNX_Object_GetInventoryItemCount
- NWNX_Object_OverrideSpellProjectileVFX
- NWNX_Object_GetLastSpellInstant
- NWNX_Object_SetTrapCreator
- NWNX_Object_GetLocalizedName
- NWNX_Object_SetLocalizedName
- NWNX_Object_GetLocalizedDescription
- NWNX_Object_SetLocalizedDescription

### Plugins/Player/NWScript/nwnx_player_qbs.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Player/NWScript/nwnx_player_qbs.nss); blob 2987f5f8a2066213b2b8b3a78e5b92b694d15c47; 16 matches.

- NWNX_Player_QBS_Empty
- NWNX_Player_QBS_UseItem
- NWNX_Player_QBS_EquipItem
- NWNX_Player_QBS_CastSpell
- NWNX_Player_QBS_UseSkill
- NWNX_Player_QBS_UseFeat
- NWNX_Player_QBS_StartDialog
- NWNX_Player_QBS_Attack
- NWNX_Player_QBS_Emote
- NWNX_Player_QBS_ToggleMode
- NWNX_Player_QBS_Examine
- NWNX_Player_QBS_Barter
- NWNX_Player_QBS_QuickChat
- NWNX_Player_QBS_PossessFamiliar
- NWNX_Player_QBS_UseSpecialAbility
- NWNX_Player_QBS_Command

### Plugins/Player/NWScript/nwnx_player.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Player/NWScript/nwnx_player.nss); blob 32266a9c841e1ad8dd42cb9daeb6d857adb3ea10; 61 matches.

- NWNX_Player_ForcePlaceableExamineWindow
- NWNX_Player_ForcePlaceableInventoryWindow
- NWNX_Player_StartGuiTimingBar
- NWNX_Player_StopGuiTimingBar
- NWNX_Player_SetAlwaysWalk
- NWNX_Player_GetQuickBarSlot
- NWNX_Player_SetQuickBarSlot
- NWNX_Player_GetBicFileName
- NWNX_Player_ShowVisualEffect
- NWNX_Player_MusicBackgroundChangeDay
- NWNX_Player_MusicBackgroundChangeNight
- NWNX_Player_MusicBackgroundStart
- NWNX_Player_MusicBackgroundStop
- NWNX_Player_MusicBattleChange
- NWNX_Player_MusicBattleStart
- NWNX_Player_MusicBattleStop
- NWNX_Player_PlaySound
- NWNX_Player_SetPlaceableUsable
- NWNX_Player_SetRestDuration
- NWNX_Player_ApplyInstantVisualEffectToObject
- NWNX_Player_UpdateCharacterSheet
- NWNX_Player_OpenInventory
- NWNX_Player_GetAreaExplorationState
- NWNX_Player_SetAreaExplorationState
- NWNX_Player_SetRestAnimation
- NWNX_Player_SetObjectVisualTransformOverride
- NWNX_Player_ApplyLoopingVisualEffectToObject
- NWNX_Player_SetPlaceableNameOverride
- NWNX_Player_GetQuestCompleted
- NWNX_Player_SetPersistentLocation
- NWNX_Player_UpdateItemName
- NWNX_Player_PossessCreature
- NWNX_Player_GetPlatformId
- NWNX_Player_GetLanguage
- NWNX_Player_SetResManOverride
- NWNX_Player_SetCustomToken
- NWNX_Player_SetCreatureNameOverride
- NWNX_Player_FloatingTextStringOnCreature
- NWNX_Player_ToggleDM
- NWNX_Player_SetObjectMouseCursorOverride
- NWNX_Player_SetObjectHiliteColorOverride
- NWNX_Player_RemoveEffectFromTURD
- NWNX_Player_SetSpawnLocation
- NWNX_Player_SendDMAllCreatorLists
- NWNX_Player_AddCustomJournalEntry
- NWNX_Player_GetJournalEntry
- NWNX_Player_CloseStore
- NWNX_Player_SetTlkOverride
- NWNX_Player_ReloadTlk
- NWNX_Player_UpdateWind
- NWNX_Player_UpdateSkyBox
- NWNX_Player_UpdateFogColor
- NWNX_Player_UpdateFogAmount
- NWNX_Player_GetGameObject
- NWNX_Player_GetControllingPlayer
- NWNX_Player_SetObjectUiDiscoveryMaskOverride
- NWNX_Player_SendPartyInvite
- NWNX_Player_GetTURD
- NWNX_Player_ReloadColorPalettes
- NWNX_Player_GetOpenStore
- NWNX_Player_ReloadResources

### Plugins/Profiler/NWScript/nwnx_profiler.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Profiler/NWScript/nwnx_profiler.nss); blob 3a516a472fff59569e21d546fc5c98f4dc4f6ffe; 2 matches.

- NWNX_Profiler_PushPerfScope
- NWNX_Profiler_PopPerfScope

### Plugins/Race/NWScript/nwnx_race_2da.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Race/NWScript/nwnx_race_2da.nss); blob cacd9d24d4ceaeed00e4474bfc7420ad697a50b4; 2 matches.

- NWNX_Race_GetModifierConstant
- NWNX_Race_LoadRacialModifiers

### Plugins/Race/NWScript/nwnx_race.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Race/NWScript/nwnx_race.nss); blob 3b8922832e6b2d45fe65e61a0a09fddf80ac4451; 5 matches.

- NWNX_Race_SetRacialModifier
- NWNX_Race_GetParentRace
- NWNX_Race_SetFavoredEnemyFeat
- NWNX_Race_SuppressCreatureRaceEffects
- NWNX_Race_ReactivateCreatureRaceEffects

### Plugins/Redis/NWScript/nwnx_redis_lib.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Redis/NWScript/nwnx_redis_lib.nss); blob ce931a2b618eb6b0ad7809e11af06a81b940ee88; 6 matches.

- NWNX_Redis_GetResultType
- NWNX_Redis_GetArrayLength
- NWNX_Redis_GetArrayElement
- NWNX_Redis_GetResultAsFloat
- NWNX_Redis_GetResultAsInt
- NWNX_Redis_GetResultAsString

### Plugins/Redis/NWScript/nwnx_redis_ps.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Redis/NWScript/nwnx_redis_ps.nss); blob ca03f317c0c3018d5c535907f738ebda7d19d48e; 0 matches.

No matching declaration.

### Plugins/Redis/NWScript/nwnx_redis_short.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Redis/NWScript/nwnx_redis_short.nss); blob 9dd8a6efd32a26118655c0aab4cedf8a3958b8b4; 0 matches.

No matching declaration.

### Plugins/Redis/NWScript/nwnx_redis.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Redis/NWScript/nwnx_redis.nss); blob 9c88eb2e45b1174e7d7cb1674242134b4f36e944; 223 matches.

- NWNX_Redis_APPEND
- NWNX_Redis_AUTH
- NWNX_Redis_BGREWRITEAOF
- NWNX_Redis_BGSAVE
- NWNX_Redis_BITCOUNT
- NWNX_Redis_BITFIELD
- NWNX_Redis_BITOP
- NWNX_Redis_BITPOS
- NWNX_Redis_BLPOP
- NWNX_Redis_BRPOP
- NWNX_Redis_BRPOPLPUSH
- NWNX_Redis_BZPOPMIN
- NWNX_Redis_BZPOPMAX
- NWNX_Redis_CLIENT_ID
- NWNX_Redis_CLIENT_KILL
- NWNX_Redis_CLIENT_LIST
- NWNX_Redis_CLIENT_GETNAME
- NWNX_Redis_CLIENT_PAUSE
- NWNX_Redis_CLIENT_REPLY
- NWNX_Redis_CLIENT_SETNAME
- NWNX_Redis_CLIENT_UNBLOCK
- NWNX_Redis_CLUSTER_ADDSLOTS
- NWNX_Redis_CLUSTER_COUNT_FAILURE_REPORTS
- NWNX_Redis_CLUSTER_COUNTKEYSINSLOT
- NWNX_Redis_CLUSTER_DELSLOTS
- NWNX_Redis_CLUSTER_FAILOVER
- NWNX_Redis_CLUSTER_FORGET
- NWNX_Redis_CLUSTER_GETKEYSINSLOT
- NWNX_Redis_CLUSTER_INFO
- NWNX_Redis_CLUSTER_KEYSLOT
- NWNX_Redis_CLUSTER_MEET
- NWNX_Redis_CLUSTER_NODES
- NWNX_Redis_CLUSTER_REPLICATE
- NWNX_Redis_CLUSTER_RESET
- NWNX_Redis_CLUSTER_SAVECONFIG
- NWNX_Redis_CLUSTER_SET_CONFIG_EPOCH
- NWNX_Redis_CLUSTER_SETSLOT
- NWNX_Redis_CLUSTER_SLAVES
- NWNX_Redis_CLUSTER_REPLICAS
- NWNX_Redis_CLUSTER_SLOTS
- NWNX_Redis_COMMAND
- NWNX_Redis_COMMAND_COUNT
- NWNX_Redis_COMMAND_GETKEYS
- NWNX_Redis_COMMAND_INFO
- NWNX_Redis_CONFIG_GET
- NWNX_Redis_CONFIG_REWRITE
- NWNX_Redis_CONFIG_SET
- NWNX_Redis_CONFIG_RESETSTAT
- NWNX_Redis_DBSIZE
- NWNX_Redis_DEBUG_OBJECT
- NWNX_Redis_DEBUG_SEGFAULT
- NWNX_Redis_DECR
- NWNX_Redis_DECRBY
- NWNX_Redis_DEL
- NWNX_Redis_DISCARD
- NWNX_Redis_DUMP
- NWNX_Redis_ECHO
- NWNX_Redis_EVAL
- NWNX_Redis_EVALSHA
- NWNX_Redis_EXEC
- NWNX_Redis_EXISTS
- NWNX_Redis_EXPIRE
- NWNX_Redis_EXPIREAT
- NWNX_Redis_FLUSHALL
- NWNX_Redis_FLUSHDB
- NWNX_Redis_GEOADD
- NWNX_Redis_GEOHASH
- NWNX_Redis_GEOPOS
- NWNX_Redis_GEODIST
- NWNX_Redis_GEORADIUS
- NWNX_Redis_GEORADIUSBYMEMBER
- NWNX_Redis_GET
- NWNX_Redis_GETBIT
- NWNX_Redis_GETRANGE
- NWNX_Redis_GETSET
- NWNX_Redis_HDEL
- NWNX_Redis_HEXISTS
- NWNX_Redis_HGET
- NWNX_Redis_HGETALL
- NWNX_Redis_HINCRBY
- NWNX_Redis_HINCRBYFLOAT
- NWNX_Redis_HKEYS
- NWNX_Redis_HLEN
- NWNX_Redis_HMGET
- NWNX_Redis_HMSET
- NWNX_Redis_HSET
- NWNX_Redis_HSETNX
- NWNX_Redis_HSTRLEN
- NWNX_Redis_HVALS
- NWNX_Redis_INCR
- NWNX_Redis_INCRBY
- NWNX_Redis_INCRBYFLOAT
- NWNX_Redis_INFO
- NWNX_Redis_KEYS
- NWNX_Redis_LASTSAVE
- NWNX_Redis_LINDEX
- NWNX_Redis_LINSERT
- NWNX_Redis_LLEN
- NWNX_Redis_LPOP
- NWNX_Redis_LPUSH
- NWNX_Redis_LPUSHX
- NWNX_Redis_LRANGE
- NWNX_Redis_LREM
- NWNX_Redis_LSET
- NWNX_Redis_LTRIM
- NWNX_Redis_MEMORY_DOCTOR
- NWNX_Redis_MEMORY_HELP
- NWNX_Redis_MEMORY_MALLOC_STATS
- NWNX_Redis_MEMORY_PURGE
- NWNX_Redis_MEMORY_STATS
- NWNX_Redis_MEMORY_USAGE
- NWNX_Redis_MGET
- NWNX_Redis_MIGRATE
- NWNX_Redis_MONITOR
- NWNX_Redis_MOVE
- NWNX_Redis_MSET
- NWNX_Redis_MSETNX
- NWNX_Redis_MULTI
- NWNX_Redis_OBJECT
- NWNX_Redis_PERSIST
- NWNX_Redis_PEXPIRE
- NWNX_Redis_PEXPIREAT
- NWNX_Redis_PFADD
- NWNX_Redis_PFCOUNT
- NWNX_Redis_PFMERGE
- NWNX_Redis_PING
- NWNX_Redis_PSETEX
- NWNX_Redis_PUBSUB
- NWNX_Redis_PTTL
- NWNX_Redis_PUBLISH
- NWNX_Redis_QUIT
- NWNX_Redis_RANDOMKEY
- NWNX_Redis_READONLY
- NWNX_Redis_READWRITE
- NWNX_Redis_RENAME
- NWNX_Redis_RENAMENX
- NWNX_Redis_RESTORE
- NWNX_Redis_ROLE
- NWNX_Redis_RPOP
- NWNX_Redis_RPOPLPUSH
- NWNX_Redis_RPUSH
- NWNX_Redis_RPUSHX
- NWNX_Redis_SADD
- NWNX_Redis_SAVE
- NWNX_Redis_SCARD
- NWNX_Redis_SCRIPT_DEBUG
- NWNX_Redis_SCRIPT_EXISTS
- NWNX_Redis_SCRIPT_FLUSH
- NWNX_Redis_SCRIPT_KILL
- NWNX_Redis_SCRIPT_LOAD
- NWNX_Redis_SDIFF
- NWNX_Redis_SDIFFSTORE
- NWNX_Redis_SELECT
- NWNX_Redis_SET
- NWNX_Redis_SETBIT
- NWNX_Redis_SETEX
- NWNX_Redis_SETNX
- NWNX_Redis_SETRANGE
- NWNX_Redis_SHUTDOWN
- NWNX_Redis_SINTER
- NWNX_Redis_SINTERSTORE
- NWNX_Redis_SISMEMBER
- NWNX_Redis_SLAVEOF
- NWNX_Redis_REPLICAOF
- NWNX_Redis_SLOWLOG
- NWNX_Redis_SMEMBERS
- NWNX_Redis_SMOVE
- NWNX_Redis_SORT
- NWNX_Redis_SPOP
- NWNX_Redis_SRANDMEMBER
- NWNX_Redis_SREM
- NWNX_Redis_STRLEN
- NWNX_Redis_SUNION
- NWNX_Redis_SUNIONSTORE
- NWNX_Redis_SWAPDB
- NWNX_Redis_SYNC
- NWNX_Redis_TIME
- NWNX_Redis_TOUCH
- NWNX_Redis_TTL
- NWNX_Redis_TYPE
- NWNX_Redis_UNLINK
- NWNX_Redis_UNWATCH
- NWNX_Redis_WAIT
- NWNX_Redis_WATCH
- NWNX_Redis_ZADD
- NWNX_Redis_ZCARD
- NWNX_Redis_ZCOUNT
- NWNX_Redis_ZINCRBY
- NWNX_Redis_ZINTERSTORE
- NWNX_Redis_ZLEXCOUNT
- NWNX_Redis_ZPOPMAX
- NWNX_Redis_ZPOPMIN
- NWNX_Redis_ZRANGE
- NWNX_Redis_ZRANGEBYLEX
- NWNX_Redis_ZREVRANGEBYLEX
- NWNX_Redis_ZRANGEBYSCORE
- NWNX_Redis_ZRANK
- NWNX_Redis_ZREM
- NWNX_Redis_ZREMRANGEBYLEX
- NWNX_Redis_ZREMRANGEBYRANK
- NWNX_Redis_ZREMRANGEBYSCORE
- NWNX_Redis_ZREVRANGE
- NWNX_Redis_ZREVRANGEBYSCORE
- NWNX_Redis_ZREVRANK
- NWNX_Redis_ZSCORE
- NWNX_Redis_ZUNIONSTORE
- NWNX_Redis_SCAN
- NWNX_Redis_SSCAN
- NWNX_Redis_HSCAN
- NWNX_Redis_ZSCAN
- NWNX_Redis_XINFO
- NWNX_Redis_XADD
- NWNX_Redis_XTRIM
- NWNX_Redis_XDEL
- NWNX_Redis_XRANGE
- NWNX_Redis_XREVRANGE
- NWNX_Redis_XLEN
- NWNX_Redis_XREAD
- NWNX_Redis_XGROUP
- NWNX_Redis_XREADGROUP
- NWNX_Redis_XACK
- NWNX_Redis_XCLAIM
- NWNX_Redis_XPENDING

### Plugins/Rename/NWScript/nwnx_rename.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Rename/NWScript/nwnx_rename.nss); blob f7270581804a27c8acb7941646da59e91238a8ef; 3 matches.

- NWNX_Rename_SetPCNameOverride
- NWNX_Rename_GetPCNameOverride
- NWNX_Rename_ClearPCNameOverride

### Plugins/Reveal/NWScript/nwnx_reveal.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Reveal/NWScript/nwnx_reveal.nss); blob 126183062119583d239001c99a2c50301bb2f33d; 2 matches.

- NWNX_Reveal_RevealTo
- NWNX_Reveal_SetRevealToParty

### Plugins/Ruby/NWScript/nwnx_ruby.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Ruby/NWScript/nwnx_ruby.nss); blob ce377cc894503e186c3f580fe284abd096d5d0f3; 1 matches.

- NWNX_Ruby_Evaluate

### Plugins/SkillRanks/NWScript/nwnx_skillranks.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/SkillRanks/NWScript/nwnx_skillranks.nss); blob ae38d96f1b1b2dac415061b9d44b11c25b8b1d19; 10 matches.

- NWNX_SkillRanks_GetSkillFeatCountForSkill
- NWNX_SkillRanks_GetSkillFeat
- NWNX_SkillRanks_GetSkillFeatForSkillByIndex
- NWNX_SkillRanks_SetSkillFeat
- NWNX_SkillRanks_AddSkillFeatClass
- NWNX_SkillRanks_SetSkillFeatFocusModifier
- NWNX_SkillRanks_GetBlindnessPenalty
- NWNX_SkillRanks_SetBlindnessPenalty
- NWNX_SkillRanks_GetAreaModifier
- NWNX_SkillRanks_SetAreaModifier

### Plugins/SQL/NWScript/nwnx_sql.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/SQL/NWScript/nwnx_sql.nss); blob 0563934021f0d25174a12f91ed0c912187432c33; 20 matches.

- NWNX_SQL_PrepareQuery
- NWNX_SQL_ExecutePreparedQuery
- NWNX_SQL_ExecuteQuery
- NWNX_SQL_ReadyToReadNextRow
- NWNX_SQL_ReadNextRow
- NWNX_SQL_ReadDataInActiveRow
- NWNX_SQL_PreparedInt
- NWNX_SQL_PreparedString
- NWNX_SQL_PreparedFloat
- NWNX_SQL_PreparedObjectId
- NWNX_SQL_PreparedObjectFull
- NWNX_SQL_PreparedNULL
- NWNX_SQL_PreparedJson
- NWNX_SQL_ReadFullObjectInActiveRow
- NWNX_SQL_GetAffectedRows
- NWNX_SQL_GetDatabaseType
- NWNX_SQL_DestroyPreparedQuery
- NWNX_SQL_GetLastError
- NWNX_SQL_GetPreparedQueryParamCount
- NWNX_SQL_PostgreSQL_SetNextQueryResultsBinaryMode

### Plugins/Store/NWScript/nwnx_store.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Store/NWScript/nwnx_store.nss); blob 04272fdb7590a255713ea9bbd98328ddce29abec; 10 matches.

- NWNX_Store_GetIsRestrictedBuyItem
- NWNX_Store_GetBlackMarketMarkDown
- NWNX_Store_SetBlackMarketMarkDown
- NWNX_Store_GetMarkDown
- NWNX_Store_SetMarkDown
- NWNX_Store_GetMarkUp
- NWNX_Store_SetMarkUp
- NWNX_Store_GetCurrentCustomersCount
- NWNX_Store_GetBlackMarket
- NWNX_Store_SetBlackMarket

### Plugins/Tileset/NWScript/nwnx_tileset.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Tileset/NWScript/nwnx_tileset.nss); blob fa07a3796f98d7037e83dbd64b3faa5cf2629580; 15 matches.

- NWNX_Tileset_GetTilesetData
- NWNX_Tileset_GetTilesetTerrain
- NWNX_Tileset_GetTilesetCrosser
- NWNX_Tileset_GetTilesetGroupData
- NWNX_Tileset_GetTilesetGroupTile
- NWNX_Tileset_GetTileModel
- NWNX_Tileset_GetTileMinimapTexture
- NWNX_Tileset_GetTileEdgesAndCorners
- NWNX_Tileset_GetTileNumDoors
- NWNX_Tileset_GetTileDoorData
- NWNX_Tileset_SetAreaTileOverride
- NWNX_Tileset_CreateTileOverride
- NWNX_Tileset_DeleteTileOverride
- NWNX_Tileset_SetOverrideTileData
- NWNX_Tileset_DeleteOverrideTileData

### Plugins/Util/NWScript/nwnx_util.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Util/NWScript/nwnx_util.nss); blob 86bc357f14f28a45f21afbef47ed35f56f5501f4; 47 matches.

- NWNX_Util_GetCurrentScriptName
- NWNX_Util_GetAsciiTableString
- NWNX_Util_Hash
- NWNX_Util_GetModuleMtime
- NWNX_Util_GetModuleFile
- NWNX_Util_GetCustomToken
- NWNX_Util_EffectToItemProperty
- NWNX_Util_ItemPropertyToEffect
- NWNX_Util_StripColors
- NWNX_Util_GetEnvironmentVariable
- NWNX_Util_GetMinutesPerHour
- NWNX_Util_SetMinutesPerHour
- NWNX_Util_EncodeStringForURL
- NWNX_Util_GetFirstResRef
- NWNX_Util_GetNextResRef
- NWNX_Util_GetLastCreatedObject
- NWNX_Util_AddScript
- NWNX_Util_AddNSSFile
- NWNX_Util_RemoveNWNXResourceFile
- NWNX_Util_SetInstructionLimit
- NWNX_Util_GetInstructionLimit
- NWNX_Util_SetInstructionsExecuted
- NWNX_Util_GetInstructionsExecuted
- NWNX_Util_RegisterServerConsoleCommand
- NWNX_Util_UnregisterServerConsoleCommand
- NWNX_Util_GetUserDirectory
- NWNX_Util_GetScriptReturnValue
- NWNX_Util_CreateDoor
- NWNX_Util_SetItemActivator
- NWNX_Util_GetWorldTime
- NWNX_Util_SetResourceOverride
- NWNX_Util_GetResourceOverride
- NWNX_Util_GetScriptParamIsSet
- NWNX_Util_SetDawnHour
- NWNX_Util_GetDawnHour
- NWNX_Util_SetDuskHour
- NWNX_Util_GetDuskHour
- NWNX_Util_GetHighResTimeStamp
- NWNX_Util_GetTTY
- NWNX_Util_SetCurrentlyRunningEvent
- NWNX_Util_GetStringLevenshteinDistance
- NWNX_Util_UpdateClientObject
- NWNX_Util_CleanResourceDirectory
- NWNX_Util_GetModuleTlkFile
- NWNX_Util_UpdateResourceDirectory
- NWNX_Util_SetStartingLocation
- NWNX_Util_RawPrint

### Plugins/Visibility/NWScript/nwnx_visibility.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Visibility/NWScript/nwnx_visibility.nss); blob be70ed0ce9ddb0936c711b2e396efc8acdd2c55b; 2 matches.

- NWNX_Visibility_GetVisibilityOverride
- NWNX_Visibility_SetVisibilityOverride

### Plugins/Watchcat/NWScript/nwnx_watchcat.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Watchcat/NWScript/nwnx_watchcat.nss); blob 3ddadc53763f652d7632490771421a829bbfe82b; 1 matches.

- NWNX_Watchcat_DisableUntilScriptExit

### Plugins/Weapon/NWScript/nwnx_weapon.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/Weapon/NWScript/nwnx_weapon.nss); blob eced73f0e255e69731ea2d3677e08c728feb8ef6; 21 matches.

- NWNX_Weapon_SetWeaponFocusFeat
- NWNX_Weapon_SetWeaponFinesseSize
- NWNX_Weapon_GetWeaponFinesseSize
- NWNX_Weapon_SetWeaponUnarmed
- NWNX_Weapon_SetWeaponImprovedCriticalFeat
- NWNX_Weapon_SetWeaponSpecializationFeat
- NWNX_Weapon_SetEpicWeaponFocusFeat
- NWNX_Weapon_SetEpicWeaponSpecializationFeat
- NWNX_Weapon_SetEpicWeaponOverwhelmingCriticalFeat
- NWNX_Weapon_SetEpicWeaponDevastatingCriticalFeat
- NWNX_Weapon_SetWeaponOfChoiceFeat
- NWNX_Weapon_SetGreaterWeaponSpecializationFeat
- NWNX_Weapon_SetGreaterWeaponFocusFeat
- NWNX_Weapon_SetWeaponIsMonkWeapon
- NWNX_Weapon_SetOption
- NWNX_Weapon_SetDevastatingCriticalEventScript
- NWNX_Weapon_GetDevastatingCriticalEventData
- NWNX_Weapon_BypassDevastatingCritical
- NWNX_Weapon_SetOneHalfStrength
- NWNX_Weapon_GetOneHalfStrength
- NWNX_Weapon_SetMaxRangedAttackDistanceOverride

### Plugins/WebHook/NWScript/nwnx_webhook_rch.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/WebHook/NWScript/nwnx_webhook_rch.nss); blob 3555ef71adefbc30f159dfcd65c78fd2deb347cf; 1 matches.

- NWNX_WebHook_BuildMessageForWebHook

### Plugins/WebHook/NWScript/nwnx_webhook.nss

[Source](https://github.com/nwnxee/unified/blob/4674a24f8b3195e6bea782e1cdd0b2ce733b6491/Plugins/WebHook/NWScript/nwnx_webhook.nss); blob 2d7e7ed0756cef93086854a8a3d38e58cfb2fbd7; 2 matches.

- NWNX_WebHook_SendWebHookHTTPS
- NWNX_WebHook_ResendWebHookHTTPS

## Authority boundaries

Administration declarations: password reads are sensitive; player character deletion, TURD deletion and rule reload are separate destructive/repair actions. Shutdown sets the engine exit flag (Administration.cpp blob f96f1e07c8874459d6edf3427dfee08a5468e706); persistence must be verified independently. Play options 0–9 are explicitly documented ineffective; options 10–28 include PvP, pausing, single-party, validation, ban-list/allow-list interpretation, shouts and join notices, backups, dice/save behavior, spell, encounter and party rules; debug types 0–3 concern combat, saving throws, movement speed and hit dice. SetModuleName changes the advertised name, not the loaded module. SetNWSyncAdvert changes hash/URL without restart only for future connections and drops additional manifests; coordinate publication separately. MaxLevel and Administration affect the same level value. Watchcat/ThreadWatchdog can terminate stalled processes; restart requires external policy, and a kill is not equivalent to a save. HTTP, database, Redis, webhooks, script execution, dynamic libraries, experimental tweaks and arbitrary code runtimes require distinct credentials, egress and explicit authorization. Preserve script, content and ABI versions through update/rollback.

