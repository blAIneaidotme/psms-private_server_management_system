# Valheim — versioned configuration and administration catalogue

**Discovery:** 2026-12-17. **Status:** documentary, no PSMS implementation or live runtime certification. Companion to [Valheim capability inventory](VALHEIM-CAPABILITY-INVENTORY.md). Field names are evidence, not approved schema. The 2024 official guide predates 1.0; current release observed 1.0.32. Treat installed package manual/help, release and actual readback as later acceptance evidence.

## Stock configuration surface

| Argument | Documented form / default where stated | Interpretation and constraint |
|---|---|---|
| `-name` | string | advertised identity, not world filename |
| `-port` | 2456 | uses base and base+1; validate UDP, local binding and address separately from relay identity |
| `-world` | string | exact existing world name or creates world if absent; require explicit create vs existing-world intent |
| `-password` | string | secret; community wrapper reports at least five characters; verify name/world conflicts and empty-value behavior; no plaintext logging |
| `-savedir` | path | overrides world and permissions root; prevent cross-instance collisions |
| `-public` | 0 or 1; 1 | browser visibility; not an ACL or password substitute; local join depends on backend |
| `-logFile` | path | Unity output destination; write permission, retention/redaction, platform quoting |
| `-saveinterval` | 1800 seconds | automatic world save interval |
| `-backups` | 4 | rotating game-generated backup count; short and long slots |
| `-backupshort` | 7200 seconds | first backup schedule |
| `-backuplong` | 43200 seconds | subsequent backup schedule |
| `-crossplay` | presence | PlayFab relay vs default Steam; not a LAN-direct substitute |
| `-instanceid` | unique string | distinct PlayFab identity when port + MAC coincide; no socket-conflict exemption |
| `-preset` | named preset | replaces prior modifiers; argument order matters |
| `-modifier` | category and level | after preset; individual modifier groups |
| `-setkey` | key or compound key/value | additive world key; validate name, quoting, persistence and readback |

Source: [official dedicated-server guide](https://www.valheimgame.com/support/a-guide-to-dedicated-servers/). 16 named official server arguments. Headless Unity flags (`-batchmode`, `-nographics`), SteamAppId environment, wrapper-specific parameters and reported `-resetmodifiers` are separate evidence, not additions to the official count. Source examples are not secure deployment defaults. No stock seed flag, max-player flag, RCON password, HTTP API port, config XML or database connection string established. Default save roots on Windows: user profile AppData/LocalLow/IronGate/Valheim; Linux: ~/.config/unity3d/IronGate/Valheim. On macOS verify installed instructions and paths.

## World modifier settings and effective state

The official guide enumerates **7 presets**, **5 categories / 22 non-default slider selections**, **4 checkbox keys**. Normal is a default level, not another named non-default value. KeepWorlds' independent 1.0.16/17 tests report the following key mappings (not publisher guarantees; exact current build verification required).

| Preset | Reported effective modifier composition |
|---|---|
| normal | baseline default, no modifier keys |
| casual | veryeasy combat; casual death; more resources; no raids; passive mobs; unrestricted material teleport; player-based events |
| easy | easy combat; less raids |
| hard | hard combat; more raids |
| hardcore | veryhard combat; hardcore death; more raids; no map; no boss portals |
| immersive | no map; no portals; fire hazards |
| hammer | no build cost; passive mobs; raids disabled |

| Category | Non-default official selections | Key evidence from 1.0.16/17 |
|---|---|---|
| Combat | veryeasy, easy, hard, veryhard | playerdamage / enemydamage / enemyspeedsize / enemyleveluprate; respective tuples veryeasy 125/50/90/unset; easy 110/75/95/unset; hard 85/150/110/120; veryhard 70/200/120/140 |
| DeathPenalty | casual, veryeasy, easy, hard, hardcore | casual: deathkeepequip + skillreductionrate 15; veryeasy: rate 15; easy: 50; hard: deathdeleteunequipped + 150; hardcore: deathdeleteitems + deathskillsreset |
| Resources | muchless, less, more, muchmore, most | resourcerate 50, 75, 150, 200, 300 |
| Raids | none, muchless, less, more, muchmore | eventrate 0, 200, 150, 60, 30; interval scaling is inverse to frequency; 0 disables |
| Portals | casual, hard, veryhard | teleportall, nobossportals, noportals |

| Checkbox | Guide / tested evidence |
|---|---|
| nobuildcost | official; building resources waived |
| playerevents | official; per-player raid progression |
| passivemobs | official; passive enemies |
| nomap | official; map disabled |
| fire | 1.0 independent test, additional menu toggle, not enumerated in 2024 guide |

### Raw keys and state hazards

- Community-reported non-menu keys exercised: nocraftcost, noworkbench, allpiecesunlocked, allrecipesunlocked, dungeonbuild, nobuildingfall. Candidate keys observed but effect untested by source: deathkeepinventory, nopseudodrops, noheavysnow, allheavysnow, worldlevellockedtools.
- Rate identifiers: skillgainrate, skillreductionrate, staminarate, movestaminarate, staminaregenrate, eitrrate, durabilityrate, foodrate, adrenalinerate, carryweightrate; combat raw rates above. Values and ranges are not approved contract; 100 is reported baseline for percentage fields. Do not expose unsupported free-form keys as validated.
- Quote key/value as one argument, not two; invalid names can be stored without producing intended behavior. Preserve token boundaries across shell, Windows batch and wrappers. Validate exact category/name, supported level, type, units, order, and persisted result. A preset is a reset/replacement; repeated modifiers or raw keys can preserve stale keys. Removing a flag from launch settings does not necessarily remove a stored key. Reported `-resetmodifiers` is not in the publisher guide; verify before use. Distinguish preserve-world, intentional replacement, and explicit reset; never auto-reset imported worlds.
- Current saved metadata includes world keys. Confirm world is loaded, effective gameplay value, subsequent successful save and readback. No automatic mutation from a read-only inventory or startup retry. Treat world progression keys and achievement eligibility as separate from gameplay preferences. Publisher 1.0 FAQ/patches and secondary tests differ on precise eligibility; verify build, preset, cheat/custom key status and player impact; no achievement manipulation.
- Death penalties can irreversibly affect client-owned character inventory and skills. World backup does not roll those back. Require explicit player-impact acknowledgment. Server-side and player-side restoration are distinct actions.

Secondary test source: [KeepWorlds, world modifiers on dedicated servers](https://www.keepworlds.com/blog/valheim-world-modifiers). [Official 1.0 FAQ](https://www.valheimgame.com/support/valheim-1-0-faq/).

## Stock access and command surfaces

Three exact files, one case-sensitive platform user ID per line: adminlist.txt, bannedlist.txt, permittedlist.txt. Platform ID from game F2 or logs, not display name. Nonempty permitted list limits connections to entries; preserve distinction from explicit ban records. Verify reload behavior, precedence and scope before supporting online editing; avoid accidental lockout. No stock role hierarchy beyond documented admin/access lists.

Official in-game administrator commands: `kick`, `ban`, `unban`, `banned`. Community command leads: `save`, `ping`, `info`, `setworldmodifier`, `setworldpreset`, `resetworldkeys` (validate exact arguments, authority, dedicated support, version and live/persisted effect). In-game console is not proof of stdin control, remote RCON or REST. Graceful Ctrl+C is documented; OS-specific signal delivery and shutdown success must be tested. No assumption that stock devcommands or client-console commands can execute against an unmodified dedicated server. Remote control is an independent capability, not fabricated by wrapping stdout.

## Optional integration evidence — separate from stock

Pinned source revisions were fetched for documentation only; neither packages nor game files were installed. Each is independently optional. Never enable source hooks, auto-update, commands or third-party telemetry merely by discovering them.

### Community container wrapper

[README at 0ab6cdcc16dd4d152d110553f997da340c73da2f](https://github.com/community-valheim-tools/valheim-server-docker/blob/0ab6cdcc16dd4d152d110553f997da340c73da2f/README.md). **78 named environment variable / hook rows** extracted from its main table, not native CLI. Additional env-to-config aliases and legacy variables are separate. Names by table order:

`SERVER_NAME`, `SERVER_PORT`, `WORLD_NAME`, `SERVER_PASS`, `SERVER_PASS_FILE`, `SERVER_PUBLIC`, `SERVER_ARGS`, `ADMINLIST_IDS`, `BANNEDLIST_IDS`, `PERMITTEDLIST_IDS`, `CROSSPLAY`, `UPDATE_CRON`, `IDLE_DATAGRAM_WINDOW`, `IDLE_DATAGRAM_MAX_COUNT`, `UPDATE_IF_IDLE`, `RESTART_CRON`, `RESTART_IF_IDLE`, `TZ`, `BACKUPS`, `BACKUPS_CRON`, `BACKUPS_DIRECTORY`, `BACKUPS_MAX_AGE`, `BACKUPS_MAX_COUNT`, `BACKUPS_IF_IDLE`, `BACKUPS_IDLE_GRACE_PERIOD`, `BACKUPS_ZIP`, `PERMISSIONS_UMASK`, `STEAMCMD_ARGS`, `PUBLIC_TEST`, `VALHEIM_PLUS`, `VALHEIM_PLUS_REPO`, `VALHEIM_PLUS_RELEASE`, `BEPINEX`, `SUPERVISOR_HTTP`, `SUPERVISOR_HTTP_PORT`, `SUPERVISOR_HTTP_USER`, `SUPERVISOR_HTTP_PASS`, `SUPERVISOR_HTTP_PASS_FILE`, `STATUS_HTTP`, `STATUS_HTTP_PORT`, `STATUS_HTTP_CONF`, `STATUS_HTTP_HTDOCS`, `SYSLOG_REMOTE_HOST`, `SYSLOG_REMOTE_PORT`, `SYSLOG_REMOTE_AND_LOCAL`, `PUID`, `PGID`, `VALHEIM_LOG_FILTER_EMPTY`, `VALHEIM_LOG_FILTER_UTF8`, `VALHEIM_LOG_FILTER_MATCH`, `VALHEIM_LOG_FILTER_STARTSWITH`, `VALHEIM_LOG_FILTER_ENDSWITH`, `VALHEIM_LOG_FILTER_CONTAINS`, `VALHEIM_LOG_FILTER_REGEXP`, `ON_VALHEIM_LOG_FILTER_MATCH`, `ON_VALHEIM_LOG_FILTER_STARTSWITH`, `ON_VALHEIM_LOG_FILTER_ENDSWITH`, `ON_VALHEIM_LOG_FILTER_CONTAINS`, `ON_VALHEIM_LOG_FILTER_REGEXP`, `PRE_SUPERVISOR_HOOK`, `PRE_BOOTSTRAP_HOOK`, `POST_BOOTSTRAP_HOOK`, `PRE_BACKUP_HOOK`, `POST_BACKUP_HOOK`, `PRE_UPDATE_CHECK_HOOK`, `POST_UPDATE_CHECK_HOOK`, `PRE_START_HOOK`, `POST_START_HOOK`, `PRE_RESTART_HOOK`, `PRE_SERVER_LISTENING_HOOK`, `POST_SERVER_LISTENING_HOOK`, `POST_RESTART_HOOK`, `PRE_SERVER_RUN_HOOK`, `POST_SERVER_RUN_HOOK`, `PRE_SERVER_SHUTDOWN_HOOK`, `POST_SERVER_SHUTDOWN_HOOK`, `PRE_BEPINEX_CONFIG_HOOK`, `POST_BEPINEX_CONFIG_HOOK`.

Material implications: /config is persistent; /opt/valheim stores server download and depot cache, optionally persistent. Overrides of ACL files can replace existing entries. Wrapper offers idle-aware update/restart, scheduled backups, compression/count/age, log filtering/event hooks, user IDs, optional BepInEx/ValheimPlus, HTTP status and supervisor API, remote syslog. Example defaults include update every 15 minutes, scheduled restart, hourly archives, three-day retention, root user/group, and off-by-default HTTP interfaces. Do not inherit these defaults as PSMS policy; avoid shell hook injection, credential disclosure and public supervisor exposure. Status HTTP limited to public servers; verify query semantics. Wrapper backup during active saves is not certified consistent.

### RCON extension

[README](https://github.com/Tristan-dvr/ValheimRcon/blob/0df6ff7dee95414e8c1bd2f9abb34da21f3ece31/README.md) and [command reference](https://github.com/Tristan-dvr/ValheimRcon/blob/0df6ff7dee95414e8c1bd2f9abb34da21f3ece31/commands.md) at 0df6ff7dee95414e8c1bd2f9abb34da21f3ece31. BepInEx config org.tristan.rcon.cfg, default extension port base+2, password required or disabled; IP CIDR allow/deny, optional Discord delivery of command/security output (potential private player data). Restart to apply configuration. 53 documented command headings, **plugin-only**:

`kick`, `banSteamId`, `ban`, `unban`, `addAdmin`, `removeAdmin`, `addPermitted`, `removePermitted`, `adminlist`, `banlist`, `permitted`, `disconnectAll`, `give`, `heal`, `damage`, `teleport`, `findPlayer`, `players`, `spawn`, `findObjects`, `deleteObjects`, `countObjects`, `modifyObject`, `findLocation`, `prefabs`, `say`, `showMessage`, `ping`, `whisper`, `showContainer`, `addItemToContainer`, `removeItemFromContainer`, `clearContainer`, `eventsList`, `startEvent`, `stopEvent`, `currentEvent`, `persistentEvents`, `startPersistentEvent`, `stopPersistentEvent`, `serverStats`, `time`, `save`, `worldInfo`, `logs`, `consoleCommand`, `addGlobalKey`, `removeGlobalKey`, `globalKeys`, `worldModifiers`, `setWorldPreset`, `setWorldModifier`, `resetWorldModifiers`.

Read/list vs mutation/ban/destructive object/character/progression effects separately. Raw console and arbitrary/custom extension commands must not bypass authorization; response truncation and Discord side effects differ. Do not send credentials to public browser-based RCON services. Protocol security, compatibility, transport, authentication and state changes require live verification.

### Server Devcommands

[README at 511fed2bccdb1e788447684e74d20f5ff40b5c05](https://github.com/JereKuusela/valheim-dev/blob/511fed2bccdb1e788447684e74d20f5ff40b5c05/README.md). Admin client installation; full features require server-side extension. Console aliases, multiple operations, key bindings, remote server command, world changes, player handling, logs, position visibility and undo functionality are extension-specific. Documented setting rows with explicit key/default marker: **63**:

`access_private_chests`, `access_warded_areas`, `god_always_dodge`, `god_always_parry`, `auto_debugmode`, `auto_devcommands`, `auto_fly`, `auto_ghost`, `auto_god`, `automatic_item_pick_up`, `auto_nocost`, `debug_fast_teleport`, `disable_global_key`, `disable_no_map`, `disable_events`, `disable_start_shout`, `disable_unlock_messges`, `hide_shout_pings`, `ghost_ignore_sleep`, `ghost_invisibility`, `kill_remove_exclusions`, `limit_recipes_to_station`, `respect_station_level`, `max_undo_steps`, `no_clip_clear_environment`, `fly_no_clip`, `no_clip_view`, `free_fly_camera_invert`, `no_drops`, `god_no_edge`, `god_no_eitr`, `god_no_item`, `god_no_knockback`, `god_no_mist`, `ghost_no_spawns`, `god_no_stagger`, `god_no_stamina`, `god_no_weight_limit`, `map_coordinates`, `minimap_coordinates`, `alternative_biomes`, `private_players`, `server_chat`, `aliasing`, `autocomplete_equals`, `command_descriptions`, `disable_cheat_tracking`, `disable_debug_mode_keys`, `disable_help`, `disable_messages`, `disable_command`, `fly_down_key`, `fly_up_key`, `improved_autocomplete`, `improved_chat`, `mouse_wheel_bind_key`, `multiple_commands`, `substitution`, `wrapping`, `command_log_format`, `find_format`, `minimap_format`, `playerlist_format`.

Evidence count is not total executable command number or exhaustive game option count. Exclude cheat-marker manipulation from PSMS requirements. Verify privilege boundaries, privacy, identifier exactness (including upstream spelling), reversibility and destructive operations.

### Optional authoritative progression

[Valheim Enforcer README](https://github.com/MidnightsFX/valheim_enforcer/blob/3f437f6caf266585c62a6322aa4127a7f6656312/README.md), [migration](https://github.com/MidnightsFX/valheim_enforcer/blob/3f437f6caf266585c62a6322aa4127a7f6656312/docs/migration.md) and [save archives](https://github.com/MidnightsFX/valheim_enforcer/blob/3f437f6caf266585c62a6322aa4127a7f6656312/docs/save-archives.md). Both server and clients require mod; BepInEx, Jotunn and YamlDotNet dependencies. Configurable server-owned character tracking, mod version/hash checks, first-join handling, character migration from ServerCharacters (not compatible simultaneously), confiscation/skill adjustment, audits, network checks, optional coordinated archives and signed crash snapshots. Not vanilla, not consent to scan player devices or collect player data; explicit review of client-side privacy, false positives and recoverable player effects mandatory.

### Offline inspection

[fejdit README](https://github.com/community-valheim-tools/fejdit/blob/b2bc4b381da26d3d97cce0eb05ab3c93ad17513f/README.md), [world formats](https://github.com/community-valheim-tools/fejdit/blob/b2bc4b381da26d3d97cce0eb05ab3c93ad17513f/docs/world-formats.md). Read-only world/character metadata and object inspection; format-aware offline repair/rename/conversion separately, Rust 1.88+ build requirement, not official or validated. Inspect copies, never directly mutate live directories; repair/upgrade requires backup, explicit approval, comparison, verification, and rollback plan. No cheating or achievement bypass functionality selected.

## Verification boundary

Counts are separate dimensions: 16 stock CLI arguments, 7 presets, 22 non-default documented slider selections across 5 categories, 4 official toggles plus 1 newer reported toggle, 3 access files, 4 official moderation commands plus 6 secondary command leads, 78 wrapper rows, 53 RCON extension command headings, 63 Server Devcommands setting keys. Do not sum them as capabilities or treat them as installed/release-certified. Exact package manual and parser, unknown/no-op keys, runtime control availability, ACL reload, save and restore, crossplay, approved extension versions and actual user data effects remain later isolated acceptance tests. No proprietary assets in repository.
