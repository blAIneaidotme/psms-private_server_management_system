# NWN:EE native dedicated server — release-pinned evidence

2026-12-16. Supplemental to [capability inventory](NEVERWINTER-NIGHTS-EE-CAPABILITY-INVENTORY.md). Official [package index](https://nwn.beamdog.net/downloads/) and [publisher announcement](https://forums.beamdog.com/discussion/67157/server-download-packages-and-docker-support). Inspected release 8193.37-17, executable banner 8193.37-17 [26c6e573], publisher changelog 89.8193.37-17. Downloaded archive directly without authentication (not proof of redistribution rights or end-user client entitlement), verified checksum sidecar against archive, inspected file formats and Linux dependencies and ran help and first-run initialization in scratch only. No player module or persistent world was installed. No network service was exposed: startup was run under a libseccomp filter denying socket creation, binding, connection and network message calls, with isolated HOME and userdirectory, public listing disabled, no module, no active player data. First-run file creation and exit observed; module load failed because no module was provided, so console commands were recovered from executable help strings rather than issued against a running world. No proprietary binary, resource archive, generated identity, credentials or actual configuration files are committed.

## Package and platform evidence

| Item | SHA-256 or detail |
|---|---|
| nwnee-dedicated-8193.37-17.zip | e46444749cbd1f8238802b8c6d603ba8ed9252e6f1f835f2b5bd4933db6b96f3 |
| Archive size | 64,780,418 bytes; 317,618,177 uncompressed file bytes, 41 entries |
| bin/linux-x86/nwserver-linux | d6d952826b671fc62c376dca912e87f1aa45d4aa81c620e912ceb4d8e051111d |
| bin/macos/nwserver-macos | 75475f71906482c3b52bd3e14c5266c0532dadce69ffce5f5bae343a23ccb803 |
| bin/win32/nwserver.exe | 98951511ae7d06a251355f12d4f3e4b96269a2414fa3058e641afd70098690f6 |
| Linux executable MD5 | 0fa8c362e21f38321ec8fb9f6d885949 — matches pinned NWNX master requirement |
| Linux | ELF x86-64, not 32-bit despite directory name; dynamically linked (libc, libm, libpthread, librt, libdl, libgcc_s, libstdc++); local dependency resolution succeeded |
| Windows | PE32+ x86-64 GUI, DLLs packaged alongside |
| macOS | Mach-O universal x86_64 and arm64 |

Correct working directory is package/bin/linux-x86; invocation from above that directory failed base data resolution. On isolated first initialization, files included nwn.ini, nwnplayer.ini, settings.tml, cryptographic_secret, .nwnpid, cache/http.sqlite3, nwsync/nwsyncmeta.sqlite3, logs.0/nwengineLog.txt and nwserverLog1.txt. PID file is not proof of current running process; cryptographic_secret is sensitive. nwn.ini Alias paths cover crashreports, cache, NWSync, oldservervault, patch, development, modules, saves, override, HAK, currentgame, logs, temp, localvault, DM vault, servervault, database, portraits, media, TLK. nwnplayer.ini still includes CD Banned Behavior, ServerDownTimer and banned-IP/player/CD-key sections. Preserve these separately; backup scope is not just TOML.

## Native CLI catalogue

27 scheduler/startup options in executable usage, plus separately recognized -help. Module/load, capacity and admission, PvP/pausing/validation/rules, autosave, password and listing, persistence on empty, port and content distribution, quiet/interactive and instance directory.

- `-module`
- `-load`
- `-maxclients`
- `-minlevel`
- `-maxlevel`
- `-pauseandplay`
- `-pvp`
- `-servervault`
- `-elc`
- `-ilr`
- `-gametype`
- `-oneparty`
- `-difficulty`
- `-autosaveinterval`
- `-playerpassword`
- `-dmpassword`
- `-adminpassword`
- `-servername`
- `-publicserver`
- `-reloadwhenempty`
- `-port`
- `-nwsyncurl`
- `-nwsynchash`
- `-nwsyncpublishhaks`
- `-quiet`
- `-interactive`
- `-userdirectory`

Important distinctions: -load usage synopsis also includes slot, save name and module, whereas descriptive line mentions slot only; validate accepted argument combinations before automating. -oneparty help uses 0 for single party, 1 for multiple parties; opposite polarity from server.one-party-only boolean. The help explicitly identifies -adminpassword as unused. -nwsynchash can pin content instead of retrieving /latest; -nwsyncpublishhaks retains HAK advertisement even with manifest. -quiet disables standard I/O and supports background operation; -interactive allows stdin/stdout but is not a remote API. Password arguments can appear in OS process lists. Startup override behavior and persistence need validation with running module.

## Native interactive console catalogue

33 command names including exit/quit alias (32 distinct rows if exit/quit counted once). Extracted from help text embedded in exact verified Linux executable. Not executed against a loaded world.

| Commands | Requirement / distinction |
|---|---|
| status, clientinfo | Observe server/player state; player selector may be ID, CD key or name; minimize identity exposure |
| kick | Disconnect selected player |
| listbans, banip, bankey, banname, unbanip, unbankey, unbanname | Inspect and maintain independent ban lists; wildcard IP/name syntax can affect multiple players |
| save, forcesave | Save slot/name; forcesave overwrites existing slot; reserve slots 0 and 1 |
| exit, quit, saveandexit | Quit alone is distinct from save-and-exit; verify durability and exit |
| module, load | Switch to named module or saved slot; not the same as restarting |
| say | Broadcast |
| export | Save all active player characters; does not establish full world backup |
| maxclients, minlevel, maxlevel, pauseandplay, elc, ilr, oneparty, difficulty, autosaveinterval | Runtime setting surface; verify persistence and effect |
| playerpassword, dmpassword, adminpassword, servername | Empty player password removes protection; empty DM password disables DM login; admin password unused |
| help | Discover command surface per installed build |

## All 91 first-run settings bindings

Parsed generated TOML with Python tomllib: 91 populated leaf settings and 91 entries in ~~schema.binds. Table is the *schema default*, not necessarily the effective value when a file/ENV/CLI overrides it. Constraints are schema-declared bounds or allowed values; dash denotes no additional constraint in extracted table, not arbitrary valid semantics. Boolean/string type follows default. Do not publish actual operator-configured values. This is a complete list of the extracted server build's named schema settings, not the client schema or all legacy INI/server command options.

| Binding | Default | Constraint |
|---|---|---|
| campaigndb.storage.compression.enabled | true | — |
| game.language.codepage | "" | empty, cp1250, cp1251, cp1252 |
| game.language.override | "" | empty, en, fr, de, es, it, pl |
| game.log.debug.assert | false | — |
| game.log.debug.network | false | — |
| game.log.debug.nui | false | — |
| game.log.debug.scriptvm | false | — |
| instrumentation.tracy.enabled | false | — |
| instrumentation.tracy.port | 8086 | 1–65535 |
| masterserver.key-authentication.enforce-on-private-networks | false | — |
| masterserver.key-authentication.mode | always | always, last-known, if-reachable |
| net.http.disk-cache.compression.enabled | true | — |
| net.http.disk-cache.enabled | true | — |
| net.http.disk-cache.size | 100 | 10–1024 |
| net.http.max-concurrent-connections | 20 | 1–100 |
| net.http.ssl.cabundle | "" | — |
| net.http.ssl.capath | "" | — |
| net.http.ssl.require | false | — |
| net.udp.window.timeout | 60000 | 30000–300000 |
| nwscript.debugger.address | 127.0.0.1 | — |
| nwscript.debugger.enabled | false | — |
| nwscript.debugger.port | 5122 | 1–65535 |
| nwscript.nwnx.handler.abort-script-without-nwnx | true | — |
| ruleset.always-roll-max-hitpoints-on-levelup | false | — |
| ruleset.combat.max-ability-bonus | 12 | 0–255 |
| ruleset.combat.max-ability-penalty | 30 | 0–255 |
| ruleset.combat.max-attack-bonus | 20 | 0–255 |
| ruleset.combat.max-damage-bonus | 100 | 0–255 |
| ruleset.combat.max-saving-throw-bonus | 20 | 0–255 |
| ruleset.combat.max-skill-bonus | 50 | 0–255 |
| ruleset.combat.sticky-modes | false | — |
| ruleset.difficulty | 1 | 1, 2, 3, 4 |
| ruleset.encounters.always-reset | false | — |
| ruleset.enforce-legal-characters | true | — |
| ruleset.hide-hitpoints-gained-on-levelup | false | — |
| ruleset.item-level-restrictions | false | — |
| ruleset.max-character-level | 40 | 1–40 |
| ruleset.min-character-level | 1 | 1–40 |
| ruleset.natural-ones-fail-saving-throws | true | — |
| ruleset.show-active-effects | true | — |
| ruleset.show-challenge-ratings | true | — |
| ruleset.validate-spells | true | — |
| server.allow-player-pausing | false | — |
| server.autosave.enabled | false | — |
| server.autosave.interval | 5 | 1–30 |
| server.disallow-shouting | false | — |
| server.identity.game-region | 0 | — |
| server.identity.game-type | 0 | — |
| server.identity.name | Server | — |
| server.identity.public | true | — |
| server.log.creature-deaths.enabled | false | — |
| server.log.debug-mode-sends-to-players.enabled | true | — |
| server.log.rotation.enabled | true | — |
| server.login.admin-password | "" | — |
| server.login.dm-password | "" | — |
| server.login.max-players | 6 | 1–255 |
| server.login.player-dm.enabled | true | — |
| server.login.player-password | "" | — |
| server.net.accept-relayed-connections | true | — |
| server.net.port | 5121 | 1–65535 |
| server.one-party-only | true | — |
| server.player-party-control | false | — |
| server.pvp-mode | 1 | 0, 1, 2 |
| server.reload-when-empty | true | — |
| server.restore-spell-uses-on-login | false | — |
| server.savegames-store-characters | true | — |
| server.savegames-vault-characters-only | false | — |
| server.show-dm-join-messages | true | — |
| server.show-player-join-messages | true | — |
| server.tweaks.2da-engine-cache-size | 11 | 1–1000 |
| server.tweaks.2da-user-cache-size | 10 | 1–1000 |
| server.tweaks.game-obj-update-interval | 200000 | 0–500000 |
| server.tweaks.game-obj-update-interval-loading | 20000 | 0–500000 |
| server.tweaks.game-object-cache-size | 16 | 12–20 |
| server.tweaks.message-limit | 400 | 400–65535 |
| server.tweaks.message-limit-loading | 2000 | 400–65535 |
| server.tweaks.power-saving.clients-required-to-disable | 1 | 0–255 |
| server.tweaks.resman.max-memory-usage | 0.125 | 0.01–0.8 |
| server.tweaks.threaded-timers-resolution | 100 | 1–1000 |
| server.tweaks.use-threaded-timers | true | — |
| server.vault.backup-server-characters | false | — |
| server.vault.by-player-name | false | — |
| server.vault.mode | 1 | 0, 1 |
| server.vault.sticky-player-names | false | — |
| server.vault.suppress-base | false | — |
| sqlite3.busy-timeout.milliseconds | 3000 | 0–60000 |
| sqlite3.trace.profile.enabled | false | — |
| sqlite3.trace.profile.threshold-msec | 800 | 0–60000 |
| sqlite3.trace.stmt.enabled | false | — |
| taskmanager.threadpool.max-mutex-wait-time | 5000 | 100–100000 |
| taskmanager.threadpool.max-size | 0 | 0–128 |

15 explicitly deprecated schema bindings: server.experimental.enhanced-pathfinding; nwscript.log.script-execution.enabled; nwscript.vm.profiling.enabled; net.http.ssl.verify.ocsp-stapling; nwsync.storage.compression; nwsync.storage.sqlite-shard-count; nwsync.auto-delete-dangling-data; nwsync.auto-delete-dangling-data-grace-days; nwsync.storage.auto-compact-shards.enabled; nwsync.transfer.flush.async; nwsync.transfer.flush.max-files; nwsync.transfer.flush.max-megabytes; io.mmap.enabled; io.mmap.experimental.never-close-bif; instrumentation.tracy.bind-all-interfaces. Four global INI-deprecation entries: Server Options/MPEnabled and NWSync/StorageProvider, CompressionProvider, Auto Delete Dangling Data. Preserve mappings from original file before migrating; do not expose deprecated switches as current.

## Operational interpretation

Default six players with schema maximum 255 is not a tested capacity; default public listing true and reset-on-empty true are consequential for privacy/state. Autosave has separate enable and interval. Built-in debugger defaults disabled/loopback; Tracy instrumentation disabled. CD-key authentication mode defaults always; last-known and if-reachable alter availability/security when NWMaster is down; private-network enforcement independently configurable. Do not weaken authentication automatically. HTTP cache and TLS paths/requirement are not equivalent to authorization for outbound requests. Confirm game port UDP vs auxiliary TCP roles independently. SQLite tracing may reveal private data; cache and timer knobs are performance options, not benchmark evidence. Session/world/game state readiness never inferred from PID or listing alone. No original or modified game executable retained in this repository; metadata and observations only.

