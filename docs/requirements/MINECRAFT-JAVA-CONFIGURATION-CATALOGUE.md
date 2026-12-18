# Minecraft: Java Edition — versioned configuration and operational catalogue

**Discovery date:** 2026-12-18  
**Companion:** [92 grouped capability candidates](MINECRAFT-JAVA-CAPABILITY-INVENTORY.md), including source IDs used below.  
**Status:** Documentation and secondary generated-report evidence. Identifiers extracted as research leads, not executable configuration, a tested API or a promise of native availability. Do not generate production config from these lists alone.

## Evidence coverage and reproducibility

| Source/profile | Extracted index |
|---|---:|
| 26.4.1 secondary generated command report (B9) | 94 root command names; 5 explicit redirects |
| 26.4.1 secondary generated rule report (B9) | 59 namespaced game-rule names and 59 unqualified spellings |
| Paper pinned YAML documentation: `server-properties.yml` | 69 field-path leads |
| Paper pinned YAML documentation: `paper-global.yml` | 92 field-path leads |
| Paper pinned YAML documentation: `paper-world-defaults.yml` | 200 field-path leads |
| Paper pinned YAML documentation: `bukkit.yml` | 31 field-path leads |
| Paper pinned YAML documentation: `spigot.yml` | 144 field-path leads |
| Paper pinned YAML documentation: `commands.yml` | 4 field-path leads |
| Paper pinned YAML documentation: `permissions.yml` | 3 field-path leads |
| Paper pinned YAML documentation: `help.yml` | 12 field-path leads |
| Paper pinned YAML documentation: `ops-single.yml` | 4 field-path leads |
| Paper pinned YAML documentation: `whitelist-single.yml` | 2 field-path leads |
| Paper pinned YAML documentation: `banned-ips-single.yml` | 5 field-path leads |
| Paper pinned YAML documentation: `banned-players-single.yml` | 6 field-path leads |
| Paper pinned YAML documentation: `eula.yml` | 1 field-path leads |
| Paper CLI reference (1.21.11 tag in doc) | 31 argument headings |
| Paper command reference (1.21.8 tag in doc) | 22 command/subcommand heading rows |
| Paper system/environment property documentation | 46 headings |
| Paper permission reference | 121 matched distinct command permission nodes |
| Optional itzg wrapper | 75 property-to-environment entries |

Pin: PaperMC/docs `cdfc4e7611c728e15510476cdd40ca15a03d655c`; YAML source directory `src/config/paper/`; administration reference `src/content/docs/paper/admin/reference/`. Extraction method: walk indentation/key stack and select documented paths with description/default markers, excluding document headers; placeholders and nested paths retained. These are structural documentation leads, not a parser-verified schema or count of independently settable fields. CLI, system property and command counts are Markdown heading records, not counts of aliases; permission index uses unique minecraft.command.*, bukkit.command.* and paper.command.* token matches. Version headers differ; cross-check against actual target.

Pin: misode/mcmeta `26.4.1-summary`, commands/data.json blob `9aa0f326f98c1c65695002be77619ccfb5264aa6` and version.json. Secondary mirror reports Java 26.4.1, world data version 5141, protocol 779, data pack 129.0 and resource pack 104.0. Index uses direct root children and the gamerule child tree. Root membership neither guarantees dedicated-server availability nor permission, and rule parser bounds are only reported when explicit. Alias rows do not increase unique rule counts. Current native server report / API schema not obtained from a running authorized package.

Pin: itzg/docker-minecraft-server `60770052376b2a4f1b060f083b62350b5b5e2256`, `files/property-definitions.json` and `scripts/start-setupServerProperties`. Index reads each property key and its env value. Wrapper translations are compatibility leads across versions, not official game-server settings. Defaults and secret values are deliberately omitted.

## Native lifecycle and versioned management API

| Surface | Scope and constraints |
|---|---|
| Game socket | Dedicated gameplay TCP; default 25565; binding, port, protocol, client profile independent of other surfaces. |
| Console | Native server command input; command acceptance depends on readiness and authority. 26.4 rejects commands during startup. |
| Status / query | Server-list ping/status behavior and optional separate UDP query; distinct from successful login. |
| RCON | Optional separate TCP command service; protect via network isolation or appropriate secure access, not assumed TLS. |
| JMX / JVM diagnostics | Optional JMX or supported JFR and other profiling; do not expose JVM admin or diagnostics by default. |
| 1.21.9 management server | Optional WebSocket JSON-RPC with schema discovery (`rpc.discover`), bearer secret, TLS by default with keystore controls; discover actual methods for roster, whitelist, ops, settings, rules, save/stop and notifications. |
| 1.21.11 | Management version 2: typed bool/int rule handling, browser subprotocol auth with origin allowlist (empty disables this mode), activity notification. |
| 26.2 | Management version 3.0.0: opens before world ready; discovery/status during startup, heartbeats while upgrading; other calls can error. |
| 26.3 | Management version 3.1.0: upgrade start/progress/finish/fail notifications; changed whitelist default and previous-log handling. |
| 26.4.1 | Current publisher release; unchanged API schema not assumed absent direct discovery. Fixes several migration issues from previous versions. |

Native property leads include management-server-enabled, host, port, secret, TLS enabled, keystore, password, allowed-origins (revision-dependent; see wrapper divergence below) and status-heartbeat-interval. Secret is a per-instance value, not source code or a sample credential. Keystore password may be sourced through environment/JVM property/config depending on version. Discover exact precedence, transport, error semantics, procedure version and events. Native authentication does not by itself establish per-method permissions. Never send credentials or advertise unsecured admin services to players. Optional transport or capability absent means unavailable, not silently emulated.

## Native command tree — secondary report

Registered roots for exact generated report: 94; 5 explicit redirects. Integrated-server, developer/test, gameplay, read-only and privileged world-mutating operations can coexist. Revalidate dedicated availability, arguments, permission requirements and selected command target. Important maintenance candidates include save-all (including flush), save-on, save-off and stop; coordinate extension storage and guarantee restoration of autosave after maintenance. A name in this table is not authorization to execute.

| Root | Explicit redirect target |
|---|---|
| `advancement` | — |
| `attribute` | — |
| `ban` | — |
| `ban-ip` | — |
| `banlist` | — |
| `bossbar` | — |
| `clear` | — |
| `clone` | — |
| `compute` | — |
| `damage` | — |
| `data` | — |
| `datapack` | — |
| `debug` | — |
| `defaultgamemode` | — |
| `deop` | — |
| `dialog` | — |
| `difficulty` | — |
| `effect` | — |
| `enchant` | — |
| `execute` | — |
| `experience` | — |
| `fetchprofile` | — |
| `fill` | — |
| `fillbiome` | — |
| `forceload` | — |
| `function` | — |
| `gamemode` | — |
| `gamerule` | — |
| `give` | — |
| `help` | — |
| `item` | — |
| `jfr` | — |
| `kick` | — |
| `kill` | — |
| `list` | — |
| `locate` | — |
| `loot` | — |
| `me` | — |
| `msg` | — |
| `op` | — |
| `pardon` | — |
| `pardon-ip` | — |
| `particle` | — |
| `perf` | — |
| `place` | — |
| `playsound` | — |
| `posteffect` | — |
| `publish` | — |
| `random` | — |
| `recipe` | — |
| `reload` | — |
| `return` | — |
| `ride` | — |
| `rotate` | — |
| `save-all` | — |
| `save-off` | — |
| `save-on` | — |
| `say` | — |
| `schedule` | — |
| `scoreboard` | — |
| `seed` | — |
| `setblock` | — |
| `setidletimeout` | — |
| `setworldspawn` | — |
| `spawnpoint` | — |
| `spectate` | — |
| `spreadplayers` | — |
| `stop` | — |
| `stopsound` | — |
| `stopwatch` | — |
| `summon` | — |
| `swing` | — |
| `tag` | — |
| `team` | — |
| `teammsg` | — |
| `teleport` | — |
| `tell` | msg |
| `tellraw` | — |
| `test` | — |
| `tick` | — |
| `time` | — |
| `title` | — |
| `tm` | teammsg |
| `tp` | teleport |
| `transfer` | — |
| `trigger` | — |
| `unpublish` | — |
| `version` | — |
| `w` | msg |
| `waypoint` | — |
| `weather` | — |
| `whitelist` | — |
| `worldborder` | — |
| `xp` | experience |

## Native gamerule names — secondary report

All 59 namespaced rules have an unqualified counterpart in the report. Namespaced IDs are the catalogue identity. Preserve type and bounds as observed parser metadata, not default values; absent min/max are not inferred to mean unlimited. In prior versions some of these rules used different names or were server.properties values. Scope, default, side effects, availability and current live mutability remain to be tested.

| Rule | Argument | Explicit minimum | Explicit maximum |
|---|---|---|---|
| `minecraft:advance_time` | bool | not stated | not stated |
| `minecraft:advance_weather` | bool | not stated | not stated |
| `minecraft:allow_entering_nether_using_portals` | bool | not stated | not stated |
| `minecraft:block_drops` | bool | not stated | not stated |
| `minecraft:block_explosion_drop_decay` | bool | not stated | not stated |
| `minecraft:command_block_output` | bool | not stated | not stated |
| `minecraft:command_blocks_work` | bool | not stated | not stated |
| `minecraft:drowning_damage` | bool | not stated | not stated |
| `minecraft:elytra_movement_check` | bool | not stated | not stated |
| `minecraft:ender_pearls_vanish_on_death` | bool | not stated | not stated |
| `minecraft:entity_drops` | bool | not stated | not stated |
| `minecraft:fall_damage` | bool | not stated | not stated |
| `minecraft:fire_damage` | bool | not stated | not stated |
| `minecraft:fire_spread_radius_around_player` | integer | -1 | not stated |
| `minecraft:forgive_dead_players` | bool | not stated | not stated |
| `minecraft:freeze_damage` | bool | not stated | not stated |
| `minecraft:global_sound_events` | bool | not stated | not stated |
| `minecraft:immediate_respawn` | bool | not stated | not stated |
| `minecraft:keep_inventory` | bool | not stated | not stated |
| `minecraft:lava_source_conversion` | bool | not stated | not stated |
| `minecraft:limited_crafting` | bool | not stated | not stated |
| `minecraft:locator_bar` | bool | not stated | not stated |
| `minecraft:log_admin_commands` | bool | not stated | not stated |
| `minecraft:max_block_modifications` | integer | 1 | not stated |
| `minecraft:max_command_forks` | integer | 0 | not stated |
| `minecraft:max_command_sequence_length` | integer | 0 | not stated |
| `minecraft:max_entity_cramming` | integer | 0 | not stated |
| `minecraft:max_minecart_speed` | integer | 1 | 1000 |
| `minecraft:max_snow_accumulation_height` | integer | 0 | 8 |
| `minecraft:mob_drops` | bool | not stated | not stated |
| `minecraft:mob_explosion_drop_decay` | bool | not stated | not stated |
| `minecraft:mob_griefing` | bool | not stated | not stated |
| `minecraft:natural_health_regeneration` | bool | not stated | not stated |
| `minecraft:player_movement_check` | bool | not stated | not stated |
| `minecraft:players_nether_portal_creative_delay` | integer | 0 | not stated |
| `minecraft:players_nether_portal_default_delay` | integer | 0 | not stated |
| `minecraft:players_sleeping_percentage` | integer | 0 | not stated |
| `minecraft:projectiles_can_break_blocks` | bool | not stated | not stated |
| `minecraft:pvp` | bool | not stated | not stated |
| `minecraft:raids` | bool | not stated | not stated |
| `minecraft:random_tick_speed` | integer | 0 | not stated |
| `minecraft:reduced_debug_info` | bool | not stated | not stated |
| `minecraft:respawn_radius` | integer | 0 | not stated |
| `minecraft:send_command_feedback` | bool | not stated | not stated |
| `minecraft:show_advancement_messages` | bool | not stated | not stated |
| `minecraft:show_death_messages` | bool | not stated | not stated |
| `minecraft:spawn_mobs` | bool | not stated | not stated |
| `minecraft:spawn_monsters` | bool | not stated | not stated |
| `minecraft:spawn_patrols` | bool | not stated | not stated |
| `minecraft:spawn_phantoms` | bool | not stated | not stated |
| `minecraft:spawn_wandering_traders` | bool | not stated | not stated |
| `minecraft:spawn_wardens` | bool | not stated | not stated |
| `minecraft:spawner_blocks_work` | bool | not stated | not stated |
| `minecraft:spectators_generate_chunks` | bool | not stated | not stated |
| `minecraft:spread_vines` | bool | not stated | not stated |
| `minecraft:tnt_explodes` | bool | not stated | not stated |
| `minecraft:tnt_explosion_drop_decay` | bool | not stated | not stated |
| `minecraft:universal_anger` | bool | not stated | not stated |
| `minecraft:water_source_conversion` | bool | not stated | not stated |

## Paper documentation configuration-layer index

This is Paper-source documentation, not a shipped vanilla 26.4.1 properties file. Global configuration resides in config/paper-global.yml; inheritable default world configuration in config/paper-world-defaults.yml; newer world-specific paper-world.yml paths depend on dimension layout. Bukkit/Spigot layers and plugin-specific files remain distinct. `permissions.yml` declares metadata/defaults; it is not equivalent to a complete permission-management plugin. Operator/ban/allowlist rows are record examples not accounts, passwords, or entry limits. `eula.yml` is the documentation source name, not the runtime file extension (native eula.txt). Fields below may be historical or docs-only; verify deprecated keys, templates and dynamically keyed structures.

### server-properties.yml — 69 extracted field-path leads

- `accept-transfers`
- `allow-flight`
- `broadcast-console-to-ops`
- `broadcast-rcon-to-ops`
- `bug-report-link`
- `chat-spam-threshold-seconds`
- `command-spam-threshold-seconds`
- `debug`
- `difficulty`
- `enable-code-of-conduct`
- `enable-jmx-monitoring`
- `enable-query`
- `enable-rcon`
- `enable-status`
- `enforce-secure-profile`
- `enforce-whitelist`
- `entity-broadcast-range-percentage`
- `force-gamemode`
- `function-permission-level`
- `gamemode`
- `generate-structures`
- `generator-settings`
- `hardcore`
- `hide-online-players`
- `initial-disabled-packs`
- `initial-enabled-packs`
- `level-name`
- `level-seed`
- `level-type`
- `log-ips`
- `management-server-enabled`
- `management-server-host`
- `management-server-port`
- `management-server-secret`
- `management-server-tls-enabled`
- `management-server-tls-keystore`
- `management-server-tls-keystore-password`
- `max-chained-neighbor-updates`
- `max-players`
- `max-tick-time`
- `max-world-size`
- `motd`
- `network-compression-threshold`
- `online-mode`
- `op-permission-level`
- `pause-when-empty-seconds`
- `player-idle-timeout`
- `prevent-proxy-connections`
- `query.port`
- `rate-limit`
- `rcon.password`
- `rcon.port`
- `region-file-compression`
- `require-resource-pack`
- `resource-pack`
- `resource-pack-id`
- `resource-pack-prompt`
- `resource-pack-sha1`
- `server-ip`
- `server-port`
- `simulation-distance`
- `spawn-protection`
- `status-heartbeat-interval`
- `sync-chunk-writes`
- `text-filtering-config`
- `text-filtering-version`
- `use-native-transport`
- `view-distance`
- `white-list`

### paper-global.yml — 92 extracted field-path leads

- `anticheat.obfuscation.items.all-models.also-obfuscate`
- `anticheat.obfuscation.items.all-models.dont-obfuscate`
- `anticheat.obfuscation.items.all-models.sanitize-count`
- `anticheat.obfuscation.items.enable-item-obfuscation`
- `anticheat.obfuscation.items.model-overrides.also-obfuscate`
- `anticheat.obfuscation.items.model-overrides.dont-obfuscate`
- `anticheat.obfuscation.items.model-overrides.sanitize-count`
- `block-updates.disable-chorus-plant-updates`
- `block-updates.disable-mushroom-block-updates`
- `block-updates.disable-noteblock-updates`
- `block-updates.disable-tripwire-updates`
- `chunk-loading-advanced.auto-config-send-distance`
- `chunk-loading-advanced.player-max-concurrent-chunk-generates`
- `chunk-loading-advanced.player-max-concurrent-chunk-loads`
- `chunk-loading-basic.player-max-chunk-generate-rate`
- `chunk-loading-basic.player-max-chunk-load-rate`
- `chunk-loading-basic.player-max-chunk-send-rate`
- `chunk-system.io-threads`
- `chunk-system.worker-threads`
- `collisions.enable-player-collisions`
- `collisions.send-full-pos-for-hard-colliding-entities`
- `commands.ride-command-allow-player-as-vehicle`
- `commands.server-side-dimension-suggestions`
- `commands.suggest-player-names-when-null-tab-completions`
- `console.enable-brigadier-completions`
- `console.enable-brigadier-highlighting`
- `console.has-all-permissions`
- `item-validation.book.author`
- `item-validation.book.page`
- `item-validation.book.title`
- `item-validation.book-size.page-max`
- `item-validation.book-size.total-multiplier`
- `item-validation.display-name`
- `item-validation.lore-line`
- `item-validation.resolve-selectors-in-books`
- `messages.kick.authentication-servers-down`
- `messages.kick.connection-throttle`
- `messages.kick.flying-player`
- `messages.kick.flying-vehicle`
- `messages.no-permission`
- `messages.use-display-name-in-quit-message`
- `misc.catchup-ticks`
- `misc.chat-threads.chat-executor-core-size`
- `misc.chat-threads.chat-executor-max-size`
- `misc.client-interaction-leniency-distance`
- `misc.compression-level`
- `misc.enable-nether`
- `misc.load-permissions-yml-before-plugins`
- `misc.max-joins-per-tick`
- `misc.max-tracking-combat-entries`
- `misc.prevent-negative-villager-demand`
- `misc.region-file-cache-size`
- `misc.strict-advancement-dimension-check`
- `misc.use-alternative-luck-formula`
- `misc.use-dimension-type-for-custom-spawners`
- `misc.xp-orb-groups-per-area`
- `packet-limiter.all-packets.action`
- `packet-limiter.all-packets.interval`
- `packet-limiter.all-packets.max-packet-rate`
- `packet-limiter.kick-message`
- `packet-limiter.overrides.action`
- `packet-limiter.overrides.interval`
- `packet-limiter.overrides.max-packet-rate`
- `player-auto-save.max-per-tick`
- `player-auto-save.rate`
- `proxies.bungee-cord.online-mode`
- `proxies.proxy-protocol`
- `proxies.velocity.enabled`
- `proxies.velocity.online-mode`
- `proxies.velocity.secret`
- `scoreboards.save-empty-scoreboard-teams`
- `scoreboards.track-plugin-scoreboards`
- `spam-limiter.incoming-packet-threshold`
- `spam-limiter.recipe-spam-increment`
- `spam-limiter.recipe-spam-limit`
- `spam-limiter.tab-spam-increment`
- `spam-limiter.tab-spam-limit`
- `spark.enable-immediately`
- `spark.enabled`
- `time.affects-all-worlds`
- `unsupported-settings.allow-headless-pistons`
- `unsupported-settings.allow-permanent-block-break-exploits`
- `unsupported-settings.allow-piston-duplication`
- `unsupported-settings.allow-unsafe-end-portal-teleportation`
- `unsupported-settings.oversized-item-component-sanitizer.dont-sanitize`
- `unsupported-settings.perform-username-validation`
- `unsupported-settings.skip-tripwire-hook-placement-validation`
- `unsupported-settings.skip-vanilla-damage-tick-when-shield-blocked`
- `unsupported-settings.update-equipment-on-player-actions`
- `update-checker.enabled`
- `watchdog.early-warning-delay`
- `watchdog.early-warning-every`

### paper-world-defaults.yml — 200 extracted field-path leads

- `anticheat.anti-xray.enabled`
- `anticheat.anti-xray.engine-mode`
- `anticheat.anti-xray.hidden-blocks`
- `anticheat.anti-xray.lava-obscures`
- `anticheat.anti-xray.max-block-height`
- `anticheat.anti-xray.replacement-blocks`
- `anticheat.anti-xray.update-radius`
- `anticheat.anti-xray.use-permission`
- `chunks.auto-save-interval`
- `chunks.delay-chunk-unloads-by`
- `chunks.entity-per-chunk-save-limit.experience_orb`
- `chunks.entity-per-chunk-save-limit.<entity-type>`
- `chunks.fixed-chunk-inhabited-time`
- `chunks.flush-regions-on-save`
- `chunks.max-auto-save-chunks-per-tick`
- `chunks.min-chunk-unload-count`
- `chunks.min-chunk-unload-fraction`
- `chunks.prevent-moving-into-unloaded-chunks`
- `collisions.allow-player-cramming-damage`
- `collisions.allow-vehicle-collisions`
- `collisions.fix-climbing-bypassing-cramming-rule`
- `collisions.max-entity-collisions`
- `collisions.only-players-collide`
- `command-blocks.force-follow-perm-level`
- `command-blocks.permissions-level`
- `command-blocks.time-format-pattern`
- `entities.armor-stands.do-collision-entity-lookups`
- `entities.armor-stands.tick`
- `entities.behavior.allow-spider-world-border-climbing`
- `entities.behavior.baby-zombie-movement-modifier`
- `entities.behavior.cooldown-failed-beehive-releases`
- `entities.behavior.disable-chest-cat-detection`
- `entities.behavior.disable-creeper-lingering-effect`
- `entities.behavior.disable-player-crits`
- `entities.behavior.door-breaking-difficulty.vindicator`
- `entities.behavior.door-breaking-difficulty.<entity-type>`
- `entities.behavior.ender-dragons-death-always-places-dragon-egg`
- `entities.behavior.experience-merge-max-value`
- `entities.behavior.mobs-can-always-pick-up-loot.skeletons`
- `entities.behavior.mobs-can-always-pick-up-loot.zombies`
- `entities.behavior.nerf-pigmen-from-nether-portals`
- `entities.behavior.only-merge-items-horizontally`
- `entities.behavior.parrots-are-unaffected-by-player-movement`
- `entities.behavior.phantoms-do-not-spawn-on-creative-players`
- `entities.behavior.phantoms-only-attack-insomniacs`
- `entities.behavior.phantoms-spawn-attempt-max-seconds`
- `entities.behavior.phantoms-spawn-attempt-min-seconds`
- `entities.behavior.piglins-guard-chests`
- `entities.behavior.pillager-patrols.disable`
- `entities.behavior.pillager-patrols.spawn-chance`
- `entities.behavior.pillager-patrols.spawn-delay.ticks`
- `entities.behavior.pillager-patrols.spawn-delay.per-player`
- `entities.behavior.pillager-patrols.start.day`
- `entities.behavior.pillager-patrols.start.per-player`
- `entities.behavior.player-insomnia-start-ticks`
- `entities.behavior.should-remove-dragon`
- `entities.behavior.spawner-nerfed-mobs-should-jump`
- `entities.behavior.stuck-entity-poi-retry-delay`
- `entities.behavior.zombie-villager-infection-chance`
- `entities.behavior.zombies-target-turtle-eggs`
- `entities.behavior.inactive-mob-goal-selector-throttle-rate`
- `entities.entities-target-with-follow-range`
- `entities.markers.tick`
- `entities.mob-effects.immune-to-wither-effect`
- `entities.mob-effects.spiders-immune-to-poison-effect`
- `entities.sniffer.boosted-hatch-time`
- `entities.sniffer.hatch-time`
- `entities.spawning.all-chunks-are-slime-chunks`
- `entities.spawning.alt-item-despawn-rate.enabled`
- `entities.spawning.alt-item-despawn-rate.items.cobblestone`
- `entities.spawning.alt-item-despawn-rate.items.<item-type>`
- `entities.spawning.max-arrow-despawn-invulnerability`
- `entities.spawning.count-all-mobs-for-spawning`
- `entities.spawning.creative-arrow-despawn-rate`
- `entities.spawning.despawn-range-shape`
- `entities.spawning.despawn-ranges.<mob_category>.hard`
- `entities.spawning.despawn-ranges.<mob_category>.soft`
- `entities.spawning.despawn-ranges.<mob_category>_.hard.horizontal`
- `entities.spawning.despawn-ranges.<mob_category>_.hard.vertical`
- `entities.spawning.despawn-ranges.<mob_category>_.soft.horizontal`
- `entities.spawning.despawn-ranges.<mob_category>_.soft.vertical`
- `entities.spawning.despawn-time.<entity-type>`
- `entities.spawning.disable-mob-spawner-spawn-egg-transformation`
- `entities.spawning.duplicate-uuid.mode`
- `entities.spawning.duplicate-uuid.safe-regen-delete-range`
- `entities.spawning.filter-bad-tile-entity-nbt-from-falling-blocks`
- `entities.spawning.filtered-entity-tag-nbt-paths`
- `entities.spawning.iron-golems-can-spawn-in-air`
- `entities.spawning.monster-spawn-max-light-level`
- `entities.spawning.non-player-arrow-despawn-rate`
- `entities.spawning.per-player-mob-spawns`
- `entities.spawning.scan-for-legacy-ender-dragon`
- `entities.spawning.skeleton-horse-thunder-spawn-chance`
- `entities.spawning.slime-spawn-height.slime-chunk.maximum`
- `entities.spawning.slime-spawn-height.surface-biome.minimum`
- `entities.spawning.slime-spawn-height.surface-biome.maximum`
- `entities.spawning.spawn-limits.ambient`
- `entities.spawning.spawn-limits.axolotls`
- `entities.spawning.spawn-limits.creature`
- `entities.spawning.spawn-limits.monster`
- `entities.spawning.spawn-limits.underground_water_creature`
- `entities.spawning.spawn-limits.water_ambient`
- `entities.spawning.spawn-limits.water_creature`
- `entities.spawning.ticks-per-spawn.ambient`
- `entities.spawning.ticks-per-spawn.axolotls`
- `entities.spawning.ticks-per-spawn.creature`
- `entities.spawning.ticks-per-spawn.monster`
- `entities.spawning.ticks-per-spawn.underground_water_creature`
- `entities.spawning.ticks-per-spawn.water_ambient`
- `entities.spawning.ticks-per-spawn.water_creature`
- `entities.spawning.wandering-trader.spawn-chance-failure-increment`
- `entities.spawning.wandering-trader.spawn-chance-max`
- `entities.spawning.wandering-trader.spawn-chance-min`
- `entities.spawning.wandering-trader.spawn-day-length`
- `entities.spawning.wandering-trader.spawn-minute-length`
- `entities.spawning.wateranimal-spawn-height.maximum`
- `entities.spawning.wateranimal-spawn-height.minimum`
- `entities.tracking-range-y.animal`
- `entities.tracking-range-y.display`
- `entities.tracking-range-y.enabled`
- `entities.tracking-range-y.misc`
- `entities.tracking-range-y.monster`
- `entities.tracking-range-y.other`
- `entities.tracking-range-y.player`
- `environment.disable-explosion-knockback`
- `environment.disable-ice-and-snow`
- `environment.disable-thunder`
- `environment.fire-tick-delay`
- `environment.frosted-ice.delay.max`
- `environment.frosted-ice.delay.min`
- `environment.frosted-ice.enabled`
- `environment.generate-flat-bedrock`
- `environment.fix-missing-tree-snow`
- `environment.locate-structures-outside-world-border`
- `environment.max-block-ticks`
- `environment.max-fluid-ticks`
- `environment.nether-ceiling-void-damage-height`
- `environment.optimize-explosions`
- `environment.portal-create-radius`
- `environment.portal-search-radius`
- `environment.portal-search-vanilla-dimension-scaling`
- `environment.treasure-maps.enabled`
- `environment.treasure-maps.find-already-discovered.loot-tables`
- `environment.treasure-maps.find-already-discovered.villager-trade`
- `environment.void-damage-amount`
- `environment.void-damage-min-build-height-offset`
- `environment.water-over-lava-flow-speed`
- `feature-seeds.generate-random-seeds-for-all`
- `feature-seeds.<feature-namespace>`
- `fishing-time-range.maximum`
- `fishing-time-range.minimum`
- `fixes.disable-unloaded-chunk-enderpearl-exploit`
- `fixes.falling-block-height-nerf`
- `fixes.fix-items-merging-through-walls`
- `fixes.prevent-tnt-from-moving-in-water`
- `fixes.split-overstacked-loot`
- `fixes.tnt-entity-height-nerf`
- `hopper.cooldown-when-full`
- `hopper.disable-move-event`
- `hopper.ignore-occluding-blocks`
- `lootables.auto-replenish`
- `lootables.max-refills`
- `lootables.refresh-max`
- `lootables.refresh-min`
- `lootables.reset-seed-on-fill`
- `lootables.restrict-player-reloot`
- `lootables.restrict-player-reloot-time`
- `lootables.retain-unlooted-shulker-box-loot-table-on-non-player-break`
- `maps.item-frame-cursor-limit`
- `maps.item-frame-cursor-update-interval`
- `max-growth-height.bamboo.max`
- `max-growth-height.bamboo.min`
- `max-growth-height.cactus`
- `max-growth-height.reeds`
- `misc.allow-remote-ender-dragon-respawning`
- `misc.alternate-current-update-order`
- `misc.disable-end-credits`
- `misc.disable-relative-projectile-velocity`
- `misc.disable-sprint-interruption-on-attack`
- `misc.legacy-ender-pearl-behavior`
- `misc.max-leash-distance`
- `misc.redstone-implementation`
- `misc.show-sign-click-command-failure-msgs-to-player`
- `misc.update-pathfinding-on-block-update`
- `scoreboards.allow-non-player-entities-on-scoreboards`
- `scoreboards.use-vanilla-world-scoreboard-name-coloring`
- `spawn.allow-using-signs-inside-spawn-protection`
- `tick-rates.behavior.villager.validatenearbypoi`
- `tick-rates.behavior.<entity-type>.<behavior-name>`
- `tick-rates.container-update`
- `tick-rates.dry-farmland`
- `tick-rates.grass-spread`
- `tick-rates.mob-spawner`
- `tick-rates.sensor.villager.secondarypoisensor`
- `tick-rates.sensor.<entity-type>.<sensor-name>`
- `tick-rates.wet-farmland`
- `unsupported-settings.disable-world-ticking-when-empty`
- `unsupported-settings.fix-invulnerable-end-crystal-exploit`
- `unsupported-settings.ticking.chunks`
- `unsupported-settings.ticking.block-entities`

### bukkit.yml — 31 extracted field-path leads

- `settings.allow-end`
- `settings.warn-on-overload`
- `settings.permissions-file`
- `settings.update-folder`
- `settings.plugin-profiling`
- `settings.connection-throttle`
- `settings.query-plugins`
- `settings.deprecated-verbose`
- `settings.shutdown-message`
- `settings.minimum-api`
- `settings.use-map-color-cache`
- `settings.world-container`
- `spawn-limits.monsters`
- `spawn-limits.animals`
- `spawn-limits.water-animals`
- `spawn-limits.water-ambient`
- `spawn-limits.water-underground-creature`
- `spawn-limits.axolotls`
- `spawn-limits.ambient`
- `chunk-gc.period-in-ticks`
- `ticks-per.animal-spawns`
- `ticks-per.monster-spawns`
- `ticks-per.water-spawns`
- `ticks-per.water-ambient-spawns`
- `ticks-per.water-underground-creature-spawns`
- `ticks-per.axolotl-spawns`
- `ticks-per.ambient-spawns`
- `ticks-per.autosave`
- `aliases`
- `worlds.<world>.biome-provider`
- `worlds.<world>.generator`

### spigot.yml — 144 extracted field-path leads

- `settings.debug`
- `settings.save-user-cache-on-stop-only`
- `settings.sample-count`
- `settings.timeout-time`
- `settings.restart-on-crash`
- `settings.restart-script`
- `settings.log-villager-deaths`
- `settings.log-named-deaths`
- `settings.bungeecord`
- `settings.attribute.maxAbsorption.max`
- `settings.attribute.maxHealth.max`
- `settings.attribute.movementSpeed.max`
- `settings.attribute.attackDamage.max`
- `settings.netty-threads`
- `settings.player-shuffle`
- `settings.user-cache-size`
- `settings.moved-too-quickly-multiplier`
- `settings.moved-wrongly-threshold`
- `advancements.disable-saving`
- `advancements.disabled`
- `messages.whitelist`
- `messages.unknown-command`
- `messages.server-full`
- `messages.outdated-client`
- `messages.outdated-server`
- `messages.restart`
- `world-settings`
- `world-settings.below-zero-generation-in-existing-chunks`
- `world-settings.merge-radius.exp`
- `world-settings.merge-radius.item`
- `world-settings.ticks-per.hopper-check`
- `world-settings.ticks-per.hopper-transfer`
- `world-settings.hopper-amount`
- `world-settings.hopper-can-load-chunks`
- `world-settings.hunger.combat-exhaustion`
- `world-settings.hunger.jump-sprint-exhaustion`
- `world-settings.hunger.jump-walk-exhaustion`
- `world-settings.hunger.other-multiplier`
- `world-settings.hunger.regen-exhaustion`
- `world-settings.hunger.sprint-multiplier`
- `world-settings.hunger.swim-multiplier`
- `world-settings.enable-zombie-pigmen-portal-spawns`
- `world-settings.zombie-aggressive-towards-villager`
- `world-settings.dragon-death-sound-radius`
- `world-settings.end-portal-sound-radius`
- `world-settings.hanging-tick-frequency`
- `world-settings.wither-spawn-sound-radius`
- `world-settings.item-despawn-rate`
- `world-settings.mob-spawn-range`
- `world-settings.arrow-despawn-rate`
- `world-settings.trident-despawn-rate`
- `world-settings.seed-village`
- `world-settings.seed-desert`
- `world-settings.seed-igloo`
- `world-settings.seed-jungle`
- `world-settings.seed-swamp`
- `world-settings.seed-monument`
- `world-settings.seed-shipwreck`
- `world-settings.seed-ocean`
- `world-settings.seed-outpost`
- `world-settings.seed-endcity`
- `world-settings.seed-slime`
- `world-settings.seed-nether`
- `world-settings.seed-mansion`
- `world-settings.seed-fossil`
- `world-settings.seed-portal`
- `world-settings.seed-ancientcity`
- `world-settings.seed-trailruins`
- `world-settings.seed-trialchambers`
- `world-settings.seed-buriedtreasure`
- `world-settings.seed-mineshaft`
- `world-settings.seed-stronghold`
- `world-settings.thunder-chance`
- `world-settings.entity-activation-range.animals`
- `world-settings.entity-activation-range.monsters`
- `world-settings.entity-activation-range.raiders`
- `world-settings.entity-activation-range.misc`
- `world-settings.entity-activation-range.water`
- `world-settings.entity-activation-range.villagers`
- `world-settings.entity-activation-range.flying-monsters`
- `world-settings.entity-activation-range.wake-up-inactive.animals-every`
- `world-settings.entity-activation-range.wake-up-inactive.animals-for`
- `world-settings.entity-activation-range.wake-up-inactive.animals-max-per-tick`
- `world-settings.entity-activation-range.wake-up-inactive.flying-monsters-every`
- `world-settings.entity-activation-range.wake-up-inactive.flying-monsters-for`
- `world-settings.entity-activation-range.wake-up-inactive.flying-monsters-max-per-tick`
- `world-settings.entity-activation-range.wake-up-inactive.monsters-every`
- `world-settings.entity-activation-range.wake-up-inactive.monsters-for`
- `world-settings.entity-activation-range.wake-up-inactive.monsters-max-per-tick`
- `world-settings.entity-activation-range.wake-up-inactive.villagers-every`
- `world-settings.entity-activation-range.wake-up-inactive.villagers-for`
- `world-settings.entity-activation-range.wake-up-inactive.villagers-max-per-tick`
- `world-settings.entity-activation-range.villagers-work-immunity-after`
- `world-settings.entity-activation-range.villagers-work-immunity-for`
- `world-settings.entity-activation-range.villagers-active-for-panic`
- `world-settings.entity-activation-range.tick-inactive-villagers`
- `world-settings.entity-activation-range.ignore-spectators`
- `world-settings.nerf-spawner-mobs`
- `world-settings.unload-frozen-chunks`
- `world-settings.entity-tracking-range.players`
- `world-settings.entity-tracking-range.animals`
- `world-settings.entity-tracking-range.monsters`
- `world-settings.entity-tracking-range.misc`
- `world-settings.entity-tracking-range.display`
- `world-settings.entity-tracking-range.other`
- `world-settings.growth.cactus-modifier`
- `world-settings.growth.cane-modifier`
- `world-settings.growth.melon-modifier`
- `world-settings.growth.mushroom-modifier`
- `world-settings.growth.pumpkin-modifier`
- `world-settings.growth.sapling-modifier`
- `world-settings.growth.beetroot-modifier`
- `world-settings.growth.carrot-modifier`
- `world-settings.growth.potato-modifier`
- `world-settings.growth.torchflower-modifier`
- `world-settings.growth.wheat-modifier`
- `world-settings.growth.netherwart-modifier`
- `world-settings.growth.vine-modifier`
- `world-settings.growth.cocoa-modifier`
- `world-settings.growth.bamboo-modifier`
- `world-settings.growth.sweetberry-modifier`
- `world-settings.growth.kelp-modifier`
- `world-settings.growth.twistingvines-modifier`
- `world-settings.growth.weepingvines-modifier`
- `world-settings.growth.cavevines-modifier`
- `world-settings.growth.glowberry-modifier`
- `world-settings.growth.pitcherplant-modifier`
- `world-settings.max-tick-time.tile`
- `world-settings.max-tick-time.entity`
- `world-settings.max-tnt-per-tick`
- `world-settings.view-distance`
- `world-settings.simulation-distance`
- `world-settings.verbose`
- `players.disable-saving`
- `config-version`
- `stats.disable-saving`
- `stats.forced-stats`
- `commands.tab-complete`
- `commands.send-namespaced`
- `commands.log`
- `commands.replace-commands`
- `commands.spam-exclusions`
- `commands.silent-commandblock-console`
- `commands.enable-spam-exclusions`

### commands.yml — 4 extracted field-path leads

- `command-block-overrides`
- `ignore-vanilla-permissions`
- `aliases.icanhasbukkit`
- `aliases.<alias name>`

### permissions.yml — 3 extracted field-path leads

- `<permission>`
- `<permission>.children.<permission>`
- `<permission>.description_`

### help.yml — 12 extracted field-path leads

- `general-topics.<topic name>.shortText`
- `general-topics.<topic name>.fullText`
- `general-topics.<topic name>.permission`
- `index-topics.<topic name>.shortText`
- `index-topics.<topic name>.preamble`
- `index-topics.<topic name>.permission`
- `index-topics.<topic name>.commands`
- `amended-topics.<topic name>.shortText`
- `amended-topics.<topic name>.fullText`
- `amended-topics.<topic name>.permission`
- `ignore-plugins`
- `command-topics-in-master-index`

### ops-single.yml — 4 extracted field-path leads

- `uuid`
- `name`
- `level`
- `bypassesPlayerLimit`

### whitelist-single.yml — 2 extracted field-path leads

- `uuid`
- `name`

### banned-ips-single.yml — 5 extracted field-path leads

- `ip`
- `created`
- `source`
- `expires`
- `reason`

### banned-players-single.yml — 6 extracted field-path leads

- `uuid`
- `name`
- `created`
- `source`
- `expires`
- `reason`

### eula.yml — 1 extracted field-path leads

- `eula`

## Paper startup and administrative reference

CLI overrides corresponding server.properties settings; these documentation headings alone do not prove all options exist in 26.4.1. World upgrade/cache recreation, safe mode and reset operations must be staged and recoverable. Avoid unsafe flags and unsupported broad reload; use selected profile's supported lifecycle.

### Startup argument headings (31)

- `-?, --help`
- `-C, --commands-settings <commands yml file>`
- `-P, --plugins <plugin directory>`
- `-S, --spigot-settings <yml file>`
- `-W, --universe, --world-container, --world-dir <world directory>`
- `--add-extra-plugin-dir, --add-plugin-dir <directory>`
- `--add-extra-plugin-jar, --add-plugin <jar file>`
- `-b, --bukkit-settings <yml file>`
- `-c, --config <properties file>`
- `--demo`
- `--bonusChest`
- `--eraseCache`
- `--forceUpgrade`
- `-h, --host, --server-ip <hostname or ip>`
- `--initSettings`
- `--jfrProfile`
- `--noconsole`
- `--nogui`
- `--nojline`
- `-o, --online-mode <true|false>`
- `-p, --port, --server-port <port>`
- `--paper, --paper-settings <yml file>`
- `--paper-dir, --paper-settings-directory <config directory>`
- `--pidFile <path>`
- `--recreateRegionFiles`
- `-s, --max-players, --size <value>`
- `--safeMode`
- `--server-name <name>`
- `--serverId <id>`
- `-v, --version`
- `-w, --level-name, --world <name>`

### Command headings (22, including repeated names in different namespaces/contexts)

- version (aliases: ver, about)
- plugins (alias: pl)
- help (alias: ?)
- reload (alias: spigot reload)
- spark
- tps
- mspt
- timings
- chunkinfo
- debug
- dumpitem
- dumplisteners
- dumpplugins
- entity
- fixlight
- heap
- holderinfo
- mobcaps
- playermobcaps
- reload
- syncloadinfo
- version

### JVM property and environment headings (46)

Identifiers are evidence only; do not activate version, EULA, watchdog, world-data, host or other safety-gate override flags simply because documented. Credentials must remain private.

- `paper.playerconnection.keepalive`
- `timings.bypassMax`
- `LetMeReload`
- `paper.disableChannelLimit`
- `paper.pluginMessageChannelLimit`
- `net.kyori.adventure.text.warnWhenLegacyFormattingDetected`
- `Paper.DisableClassPrioritization`
- `Paper.disableFlushConsolidate`
- `Paper.debugDynamicMissingKeys`
- `disable.watchdog`
- `paper.explicit-flush`
- `Paper.enable-sync-chunk-writes`
- `paper.debug-sync-loads`
- `Paper.ignoreWorldDataVersion`
- `Paper.bypassHostCheck`
- `paper.maxCustomChannelName`
- `Paper.maxSignLength`
- `Paper.minPrecachedDatafixVersion`
- `Paper.WorkerThreadCount`
- `Paper.MaxViewDistance`
- `Paper.excessiveTELimit`
- `io.papermc.paper.suppress.sout.nags`
- `io.papermc.paper.sout.nags.timeout`
- `io.papermc.paper.sout.nags.interval`
- `Paper.skipServerPropertiesComments`
- `paper.alwaysPrintWarningState`
- `Paper.parseYamlCommentsByDefault`
- `paperclip.patchonly`
- `Paper.IgnoreJavaVersion`
- `paper.disableStartupVersionCheck`
- `paper.useLegacyPluginLoading`
- `paper.disableOldApiSupport`
- `paper.preferSparkPlugin`
- `paper.disableWorldSymlinkValidation`
- `paper.disableMigrationDelay`
- `minecraft.api.session.host`
- `minecraft.api.services.host`
- `minecraft.api.profiles.host`
- `com.mojang.eula.agree`
- `org.bukkit.plugin.java.LibraryLoader.centralURL`
- `paper.debugEntitiesWithInvalidIds`
- `paper.maxChatCommandInputSize`
- `management.tls.keystore.password`
- `PAPER_VELOCITY_SECRET`
- `PAPER_DEFAULT_CENTRAL_REPOSITORY`
- `MINECRAFT_MANAGEMENT_TLS_KEYSTORE_PASSWORD`

### Distinct command permission node leads (121)

These reflect the documentation permissions layer, not vanilla's exact current access model. Verify built-in default access, operator roles and plugin-managed permissions separately.

- `bukkit.command.help`
- `bukkit.command.paper`
- `bukkit.command.paper.chunkinfo`
- `bukkit.command.paper.debug`
- `bukkit.command.paper.dumpitem`
- `bukkit.command.paper.dumplisteners`
- `bukkit.command.paper.dumpplugins`
- `bukkit.command.paper.entity`
- `bukkit.command.paper.fixlight`
- `bukkit.command.paper.heap`
- `bukkit.command.paper.holderinfo`
- `bukkit.command.paper.mobcaps`
- `bukkit.command.paper.playermobcaps`
- `bukkit.command.paper.reload`
- `bukkit.command.paper.syncloadinfo`
- `bukkit.command.paper.version`
- `bukkit.command.plugins`
- `bukkit.command.reload`
- `bukkit.command.restart`
- `bukkit.command.timings`
- `bukkit.command.version`
- `minecraft.command.advancement`
- `minecraft.command.attribute`
- `minecraft.command.ban`
- `minecraft.command.ban-ip`
- `minecraft.command.banlist`
- `minecraft.command.bossbar`
- `minecraft.command.chase`
- `minecraft.command.clear`
- `minecraft.command.clone`
- `minecraft.command.compute`
- `minecraft.command.damage`
- `minecraft.command.data`
- `minecraft.command.datapack`
- `minecraft.command.debug`
- `minecraft.command.debugconfig`
- `minecraft.command.debugmobspawning`
- `minecraft.command.debugpath`
- `minecraft.command.defaultgamemode`
- `minecraft.command.deop`
- `minecraft.command.dialog`
- `minecraft.command.difficulty`
- `minecraft.command.effect`
- `minecraft.command.enchant`
- `minecraft.command.execute`
- `minecraft.command.fetchprofile`
- `minecraft.command.fill`
- `minecraft.command.fillbiome`
- `minecraft.command.forceload`
- `minecraft.command.function`
- `minecraft.command.gamemode`
- `minecraft.command.gamerule`
- `minecraft.command.give`
- `minecraft.command.help`
- `minecraft.command.item`
- `minecraft.command.jfr`
- `minecraft.command.kick`
- `minecraft.command.kill`
- `minecraft.command.list`
- `minecraft.command.locate`
- `minecraft.command.loot`
- `minecraft.command.me`
- `minecraft.command.msg`
- `minecraft.command.op`
- `minecraft.command.pardon`
- `minecraft.command.pardon-ip`
- `minecraft.command.particle`
- `minecraft.command.perf`
- `minecraft.command.place`
- `minecraft.command.playsound`
- `minecraft.command.posteffect`
- `minecraft.command.publish`
- `minecraft.command.raid`
- `minecraft.command.random`
- `minecraft.command.random.reset`
- `minecraft.command.random.sequence.roll`
- `minecraft.command.random.sequence.value`
- `minecraft.command.recipe`
- `minecraft.command.reload`
- `minecraft.command.return`
- `minecraft.command.ride`
- `minecraft.command.rotate`
- `minecraft.command.save-all`
- `minecraft.command.save-off`
- `minecraft.command.save-on`
- `minecraft.command.say`
- `minecraft.command.schedule`
- `minecraft.command.scoreboard`
- `minecraft.command.seed`
- `minecraft.command.selector`
- `minecraft.command.serverpack`
- `minecraft.command.setblock`
- `minecraft.command.setidletimeout`
- `minecraft.command.setworldspawn`
- `minecraft.command.spawn_armor_trims`
- `minecraft.command.spawnpoint`
- `minecraft.command.spectate`
- `minecraft.command.spreadplayers`
- `minecraft.command.stop`
- `minecraft.command.stopsound`
- `minecraft.command.summon`
- `minecraft.command.swing`
- `minecraft.command.tag`
- `minecraft.command.team`
- `minecraft.command.teammsg`
- `minecraft.command.teleport`
- `minecraft.command.tellraw`
- `minecraft.command.test`
- `minecraft.command.tick`
- `minecraft.command.time`
- `minecraft.command.title`
- `minecraft.command.transfer`
- `minecraft.command.trigger`
- `minecraft.command.unpublish`
- `minecraft.command.version`
- `minecraft.command.warden_spawn_tracker`
- `minecraft.command.waypoint`
- `minecraft.command.weather`
- `minecraft.command.whitelist`
- `minecraft.command.worldborder`
- `minecraft.command.xp`

## Optional wrapper property mapping (75 entries)

Wrapper environment controls and persistent container mounts are separate from native config and from PSMS runtime design. Wrapper startup can overwrite/regenerate native properties (e.g. SKIP_SERVER_PROPERTIES and OVERRIDE_SERVER_PROPERTIES controls); verify precedence and mount persistence before permitting edits. No image or wrapper selected.

| Property key | Wrapper environment name |
|---|---|
| `accepts-transfers` | `ACCEPTS_TRANSFERS` |
| `allow-flight` | `ALLOW_FLIGHT` |
| `allow-nether` | `ALLOW_NETHER` |
| `announce-player-achievements` | `ANNOUNCE_PLAYER_ACHIEVEMENTS` |
| `broadcast-console-to-ops` | `BROADCAST_CONSOLE_TO_OPS` |
| `broadcast-rcon-to-ops` | `BROADCAST_RCON_TO_OPS` |
| `bug-report-link` | `BUG_REPORT_LINK` |
| `difficulty` | `DIFFICULTY` |
| `enable-command-block` | `ENABLE_COMMAND_BLOCK` |
| `enable-jmx-monitoring` | `ENABLE_JMX` |
| `enable-query` | `ENABLE_QUERY` |
| `enable-rcon` | `ENABLE_RCON` |
| `enable-status` | `ENABLE_STATUS` |
| `enforce-secure-profile` | `ENFORCE_SECURE_PROFILE` |
| `enforce-whitelist` | `ENFORCE_WHITELIST` |
| `entity-broadcast-range-percentage` | `ENTITY_BROADCAST_RANGE_PERCENTAGE` |
| `force-gamemode` | `FORCE_GAMEMODE` |
| `function-permission-level` | `FUNCTION_PERMISSION_LEVEL` |
| `gamemode` | `MODE` |
| `generate-structures` | `GENERATE_STRUCTURES` |
| `generator-settings` | `GENERATOR_SETTINGS` |
| `hardcore` | `HARDCORE` |
| `hide-online-players` | `HIDE_ONLINE_PLAYERS` |
| `initial-disabled-packs` | `INITIAL_DISABLED_PACKS` |
| `initial-enabled-packs` | `INITIAL_ENABLED_PACKS` |
| `level-name` | `LEVEL` |
| `level-seed` | `SEED` |
| `level-type` | `LEVEL_TYPE` |
| `log-ips` | `LOG_IPS` |
| `management-server-allowed-origins` | `MANAGEMENT_SERVER_ALLOWED_ORIGINS` |
| `management-server-enabled` | `MANAGEMENT_SERVER_ENABLED` |
| `management-server-host` | `MANAGEMENT_SERVER_HOST` |
| `management-server-port` | `MANAGEMENT_SERVER_PORT` |
| `management-server-secret` | `MANAGEMENT_SERVER_SECRET` |
| `management-server-tls-enabled` | `MANAGEMENT_SERVER_TLS_ENABLED` |
| `management-server-tls-keystore` | `MANAGEMENT_SERVER_TLS_KEYSTORE` |
| `management-server-tls-keystore-password` | `MANAGEMENT_SERVER_TLS_KEYSTORE_PASSWORD` |
| `max-build-height` | `MAX_BUILD_HEIGHT` |
| `max-chained-neighbor-updates` | `MAX_CHAINED_NEIGHBOR_UPDATES` |
| `max-players` | `MAX_PLAYERS` |
| `max-tick-time` | `MAX_TICK_TIME` |
| `max-world-size` | `MAX_WORLD_SIZE` |
| `motd` | `MOTD` |
| `network-compression-threshold` | `NETWORK_COMPRESSION_THRESHOLD` |
| `online-mode` | `ONLINE_MODE` |
| `op-permission-level` | `OP_PERMISSION_LEVEL` |
| `pause-when-empty-seconds` | `PAUSE_WHEN_EMPTY_SECONDS` |
| `player-idle-timeout` | `PLAYER_IDLE_TIMEOUT` |
| `prevent-proxy-connections` | `PREVENT_PROXY_CONNECTIONS` |
| `previews-chat` | `PREVIEWS_CHAT` |
| `pvp` | `PVP` |
| `query.port` | `QUERY_PORT` |
| `rate-limit` | `RATE_LIMIT` |
| `rcon.password` | `RCON_PASSWORD` |
| `rcon.port` | `RCON_PORT` |
| `region-file-compression` | `REGION_FILE_COMPRESSION` |
| `require-resource-pack` | `RESOURCE_PACK_ENFORCE` |
| `resource-pack-id` | `RESOURCE_PACK_ID` |
| `resource-pack-prompt` | `RESOURCE_PACK_PROMPT` |
| `resource-pack-sha1` | `RESOURCE_PACK_SHA1` |
| `resource-pack` | `RESOURCE_PACK` |
| `server-ip` | `SERVER_IP` |
| `server-name` | `SERVER_NAME` |
| `server-port` | `SERVER_PORT` |
| `simulation-distance` | `SIMULATION_DISTANCE` |
| `snooper-enabled` | `SNOOPER_ENABLED` |
| `spawn-animals` | `SPAWN_ANIMALS` |
| `spawn-monsters` | `SPAWN_MONSTERS` |
| `spawn-npcs` | `SPAWN_NPCS` |
| `spawn-protection` | `SPAWN_PROTECTION` |
| `status-heartbeat-interval` | `STATUS_HEARTBEAT_INTERVAL` |
| `sync-chunk-writes` | `SYNC_CHUNK_WRITES` |
| `use-native-transport` | `USE_NATIVE_TRANSPORT` |
| `view-distance` | `VIEW_DISTANCE` |
| `white-list` | `WHITELIST_PROP` |

### Documented divergence (not silent normalization)

Paper-only indexed spelling/paths: `accept-transfers`, `chat-spam-threshold-seconds`, `command-spam-threshold-seconds`, `debug`, `enable-code-of-conduct`, `text-filtering-config`, `text-filtering-version`.

Wrapper-only indexed spelling/paths: `accepts-transfers`, `allow-nether`, `announce-player-achievements`, `enable-command-block`, `management-server-allowed-origins`, `max-build-height`, `previews-chat`, `pvp`, `server-name`, `snooper-enabled`, `spawn-animals`, `spawn-monsters`, `spawn-npcs`.

Notably accept-transfers versus accepts-transfers, management-server-allowed-origins, historic PVP/nether/spawn/command block values, and current whitelist default changes require an actual version-specific generated baseline. Do not merge mapping sets or infer unused property effectiveness. Count differences reflect separate sources and versions, not missing documentation proven.

## Version-aware storage and extension evidence

- Older native dimensions commonly use root overworld, DIM-1 and DIM1; older Paper world_nether/world_the_end directory arrangements depend on profile. 26.1 moves to dimensions/<namespace>/<dimension> with dimensional region, entity and POI data and namespaced data; top-level shared data and players/data, players/advancements, players/stats. Preserve full world metadata and extension stores. Verify resourcepack storage migration, level.dat/data-history and compatibility for each actual version.
- Account/UUID, ops, allowlist, bans and identity cache are distinct from player progression. External authenticated accounts are not an operator-owned credential database. Auth and proxy forwarding mode changes may change UUID behavior. Backup/restore all state coherently.
- Paper global/world default/world override and Bukkit/Spigot config, commands, help and permissions metadata form layered options. Plugins may own independent local/external persistence. Folia region-threaded variant has explicit plugin scheduling/compatibility differences. Do not equate plugins with mod loaders.
- Fabric server launcher/loader/game/API and client/server mod dependency matching; NeoForge installer-generated Linux run.sh / Windows run.bat, libraries and user_jvm_args; Forge mod dependency declarations include version ranges and side constraints. Loader-specific launch layout, dependency download and modpack manifests require exact validation. Quilt, Sponge, Purpur, historical Bukkit/Spigot and pack-provider profiles are future profile leads, not certified combinations.
- Data packs enable/disable and ordering, worldgen/dimensions and functions; resource packs URL/hash/required client policies; both pack versions update separately. Mod/plugin JARs are executable code; acquire from trusted permitted sources, pin, hash, stage and test version/side/registry dependencies. No third-party content included.
- Velocity optional proxy/backend configuration and routing, modern/legacy forwarding variants, identity secret and firewall restrictions. Auth continuity and backend isolation must be tested; a healthy proxy does not prove a backend or world ready. Separate logical deployments and physical processes.
- Wrapper persistent mounts, generated settings, health, graceful stop and acquisition choices must be tested per image version and OS/runtime. Preserve separate native, downstream and wrapper evidence.

## Remaining coverage gaps

No direct native server-properties schema, live API rpc.discover response, exact 26.4.1 permission map, runtime launch, installed mod count, full plugin setting index, network or client connection, game-rule defaults, backup or restore test, or current OS compatibility test performed. Obtain versioned native reports with user-acquired binaries during implementation, and gather separate settings schemas and effective permissions for each selected optional profile. Index counts represent independently traceable evidence leads, not a merged settings interface, tested controls or new game-family selections.

## Evidence sources

All references examined 2026-12-18 unless pinned separately. Docs and generated reports establish documentary leads, not runtime certification.

- **B1** Mojang: [official Java dedicated server download](https://www.minecraft.net/en-us/download/server), [dedicated server setup help](https://help.minecraft.net/hc/en-us/articles/360058525452), [26.4.1 release](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-4-1).
- **B2** Mojang: [EULA](https://www.minecraft.net/en-us/eula), [usage guidelines](https://www.minecraft.net/en-us/usage-guidelines); terms and entitlements require review when acquiring and distributing software.
- **B3** Mojang: [1.20.5](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-20-5), [26.1](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-1), [26.4](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-4); [Paper migration guide](https://docs.papermc.io/paper/migration/), [Paper Java compatibility](https://docs.papermc.io/paper/getting-started/).
- **B4** Mojang: [1.21.9](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-9), [1.21.11](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-11), management protocol introduction and revision.
- **B5** Mojang: [26.2](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-2), [26.3](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-3), [26.4](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-4), [26.4.1](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-4-1).
- **B7** Paper project: documented [server properties](https://docs.papermc.io/paper/reference/server-properties/), [pinned configuration source](https://github.com/PaperMC/docs/tree/cdfc4e7611c728e15510476cdd40ca15a03d655c/src/config/paper), [pinned administration reference](https://github.com/PaperMC/docs/tree/cdfc4e7611c728e15510476cdd40ca15a03d655c/src/content/docs/paper/admin/reference). Paper evidence is not a canonical vanilla schema.
- **B8** Paper project: [documentation](https://docs.papermc.io/paper/), [pinned Paper administration reference](https://github.com/PaperMC/docs/tree/cdfc4e7611c728e15510476cdd40ca15a03d655c/src/content/docs/paper/admin/reference), [Folia project](https://github.com/PaperMC/Folia) (optional compatibility lead).
- **B9** Secondary generated report mirror, misode/mcmeta: [26.4.1 command tree](https://github.com/misode/mcmeta/blob/26.4.1-summary/commands/data.json) (blob 9aa0f326f98c1c65695002be77619ccfb5264aa6), [26.4.1 version metadata](https://github.com/misode/mcmeta/blob/26.4.1-summary/version.json); corroborate using actual authorized server report and console/API before implementation.
- **B10** Mojang: [26.1](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-1), [26.4](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-4), pack and world-format revisions; documented properties and command leads B7/B9.
- **B11** Upstream loader references: [Fabric server download](https://fabricmc.net/use/server/), [NeoForge server installation](https://docs.neoforged.net/user/docs/server/), [Forge documentation](https://docs.minecraftforge.net/en/latest/gettingstarted/modfiles/). Optional alternatives below remain leads.
- **B12** Velocity upstream: [documentation](https://docs.papermc.io/velocity/), [player information forwarding](https://docs.papermc.io/velocity/player-information-forwarding/).
- **B14** Optional itzg container wrapper: [documentation](https://docker-minecraft-server.readthedocs.io/), [pinned property mapping](https://github.com/itzg/docker-minecraft-server/blob/60770052376b2a4f1b060f083b62350b5b5e2256/files/property-definitions.json), [pinned property setup script](https://github.com/itzg/docker-minecraft-server/blob/60770052376b2a4f1b060f083b62350b5b5e2256/scripts/start-setupServerProperties). Not official vanilla config.
