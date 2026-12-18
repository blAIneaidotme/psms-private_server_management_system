# Minecraft: Java Edition — independent capability inventory

**Discovery date:** 2026-12-18  
**Status:** Documentary discovery complete at grouped-requirements level; no live server, player client, management API or migration verified by this pass.  
**Scope:** Java Edition dedicated server, with optional third-party server/loader/proxy/wrapper profiles; not Bedrock, a new game implementation, nor a compatibility promise.  
**Companion:** [configuration and operational catalogue](MINECRAFT-JAVA-CONFIGURATION-CATALOGUE.md).

## Independent platform findings

Official dedicated server distribution is a Java JAR, not a Steam depot or database emulator. Current publisher release on the discovery date is 26.4.1; older versions remain materially distinct. Java 21 is required starting with the 1.20.5 release and 26.1 changes to Java 25; specific intermediate/older releases and downstream distributions must be checked rather than extrapolated. Linux and Windows are plausible native Java hosts, subject to verified Java/runtime, platform and server compatibility. PSMS operation on a particular OS is a separate consideration from the remote server host. First-run terms, legal acquisition and user-owned game clients are separate from PSMS itself.

A logical game deployment can comprise a standalone world server or an optional proxy and multiple backend servers. The vanilla process owns persistent world and player data, whereas external account authentication is a separate service. Multiple operators may run concurrent instances with separate data, ports and resources; no requirement to run multiple deployments simultaneously for every operator.

### Version transitions with architectural consequences

| Evidence | Operational implication |
|---|---|
| 1.20.5, 26.1 (B3) | JVM dependency changes, region compression and Java Flight Recorder diagnostics are release-dependent. |
| 1.21.9, 1.21.11 (B4) | Optional JSON-RPC over WebSocket administration. Authentication, TLS, browser origin checks, method and rule typing vary by protocol version. Discover exact schema; do not expose unsupported operations. |
| 26.1 (B3) | Changed world-directory model and player-data locations. Do not infer current paths from older releases or infer migration success from process exit. |
| 26.2 (B5) | Management protocol 3.0.0 can become reachable before world startup; startup restricted to discovery/status and emits heartbeats. A successful management connection is not gameplay readiness. |
| 26.3 (B5) | Management protocol 3.1.0 adds upgrade lifecycle events, default enabled allowlist, history and log-related changes. Preserve observed rather than guessed settings and event handling. |
| 26.4, 26.4.1 (B5) | Startup console commands rejected during loading, changed network protocol and optional client-mod diagnostics; fix release addresses old-world upgrade issues. Test exact content, client and world versions. |

### Persistence is not one interchangeable save file

Older vanilla worlds have root overworld files, DIM-1/DIM1 and playerdata/advancements/stats; older Paper commonly separates world, world_nether and world_the_end. In 26.1 the modern world directory contains dimensions/minecraft/overworld, dimensions/minecraft/the_nether and dimensions/minecraft/the_end (arbitrary namespaced dimensions may also exist), their regional/entity/POI and dimension data where present, shared namespaced data, players/data, players/advancements and players/stats, and level.dat. World-provided resource packs have changed location. The actual release and distribution determine the full boundary, including custom dimensions, server authorization JSON, extension files and optional external storage. Retain pre-change backups, never assume backward conversion, and avoid two writers. A successful save-all flush does not automatically prove consistency of external mod/plugin data. Verify recovery from an isolated copy.

### Administrative surfaces and extension boundaries

Keep local console, native management API, RCON, query, player chat commands, proxy and plugin commands distinct. RCON is legacy and does not itself establish encrypted transport; disable/restrict unless appropriate. The modern management interface is optional, requires secret/TLS controls and schema discovery, and does not imply a native per-method authorization model. Paper plugin APIs and Fabric/Forge/NeoForge mod loaders are different extension paths; their configuration, dependencies, client requirements, lifecycle and save compatibility must be assessed independently. Folia and Velocity are optional specialized profiles, not universal components. Quilt, Sponge, Purpur and historical Bukkit/Spigot variants are additional profile leads; no claim of current verified compatibility or support. Data packs affect server logic; resource packs affect client presentation; executable mods/plugins are a separate trust boundary. No third-party content or proprietary client/server artifacts are bundled.

## Grouped capability candidates

**92 groups**: 55 C (potentially generalizable operational concern), 37 K (conditional or profile-specific concern). These are provisional discovery labels, not final abstractions or adapter methods. The acceptance condition is a future testable observation, not a passed test. Each identifier survives later comparison. Multiple discovered keys/commands/variants may belong to one group; do not add catalogue key counts to the candidate total.

| ID | Class | Candidate | Observable acceptance condition | Evidence |
|---|---|---|---|---|
| MC-001 | C | Authoritative server acquisition | Acquire official server JAR for selected release or snapshot; record source/version/hash independently of client. | B1,B2 |
| MC-002 | C | Explicit first-run EULA | Expose terms and require operator consent; never silently accept on first boot or via wrapper. | B1,B2 |
| MC-003 | C | Java runtime selection | Resolve compatible JDK/architecture per release; 1.20.5 Java 21 versus 26.1 Java 25, and separately verify derivative distributions. | B1,B3 |
| MC-004 | C | Linux and Windows execution | Verify native Java launch, working directory, filesystem ownership, executable and JVM options on each host OS; do not equate management host with game host. | B1,B3 |
| MC-005 | C | Artifact preservation | Maintain versioned source provenance, digest, runtime dependency inventory and authorized local cache separate from public source. | B1,B3 |
| MC-006 | C | Launch profile and overrides | Preserve effective command arguments, JVM heap/GC settings, console versus nogui choice and CLI/config precedence. | B1,B7 |
| MC-007 | C | Independent instances | Isolate directories, endpoints, memory, identities, logs and persistence across concurrently managed logical deployments. | B1,B14 |
| MC-008 | K | Alternative distribution profiles | Distinguish Mojang, Paper, mod loaders and managed wrappers; verify supported combinations and version matching. | B7,B14 |
| MC-009 | C | Update planning | Stage pinned candidate version separately from active version; compare release requirements and preserve recoverable prior files. | B1,B3 |
| MC-010 | C | Client compatibility and entitlement | Record compatible client edition/protocol; do not distribute game content or assume account entitlement. | B1,B2 |
| MC-011 | C | Game listener | Configure TCP address, port, firewall reachability and local/remote connection; do not expose unintended interfaces. | B1,B7 |
| MC-012 | C | Server status and ping | Distinguish server list response, status visibility and active gameplay; test each independently. | B7 |
| MC-013 | K | UDP query | Enable only when selected; verify independent query port/listener and information disclosure. | B7 |
| MC-014 | C | Public presentation | Manage MOTD, server icon, player listing visibility and instance identity without treating listing as proof of playability. | B7 |
| MC-015 | C | Authenticated identities | Maintain supported online account authentication and UUID rather than treating player display name as identity. | B2,B7 |
| MC-016 | C | Allowlist and enforcement | Verify admission, enforcement of active sessions and version-dependent defaults; 26.3 changed native whitelist default. | B5,B7 |
| MC-017 | C | Bans and pardons | Validate player and IP exclusion, reasons, expiry, stored records and revocation without confusing identity and address. | B7,B9 |
| MC-018 | C | Operator access | Verify operator privileges and command authorization per release; distinguish server operator from PSMS administrator. | B7,B9 |
| MC-019 | C | Capacity and exceptions | Set maximum players and verify authorized bypass behavior separately. | B7 |
| MC-020 | C | Session and idle policy | Configure idle timeout, kick and roster visibility; confirm actual player disconnect condition. | B7,B9 |
| MC-021 | K | Secure profiles and chat policy | Validate secure-profile and applicable chat/text-filtering or conduct controls; preserve changed/unsupported fields. | B7 |
| MC-022 | K | Connection controls | Manage rate limits, compression, proxy prevention and version-dependent transfer behavior as distinct options. | B7,B9 |
| MC-023 | K | Resource pack delivery | Validate URL, content hash, identity, prompt, required flag, client compatibility and permitted asset distribution. | B7,B10 |
| MC-024 | K | Proxy/backend topology | Model optional proxy and one or more backends separately; verify routing and health of each. | B12 |
| MC-025 | K | Identity forwarding | Select supported forwarding mode, restrict backend listeners and protect secrets; verify UUID continuity. | B12 |
| MC-026 | C | First start and initialization | Recognize config/EULA creation, world initialization and migration rather than assume start immediately succeeds. | B1,B3,B5 |
| MC-027 | C | Lifecycle readiness | Distinguish process running, management listener, world loading/upgrading, ready and failed; confirm playable connectivity. | B3,B5 |
| MC-028 | K | Early management API | For applicable releases, handle status/discovery-only startup phase and reject other operations until permitted. | B4,B5 |
| MC-029 | K | World-upgrade notifications | Capture start/progress/finish/failure notifications, reconnect and reconcile authoritative state. | B5 |
| MC-030 | C | Graceful stop | Use supported stop interface, observe process exit and durable saves; distinguish forced kill and crash. | B1,B9 |
| MC-031 | C | Save control | Discover save-all, flush, save-on/off support; observe success, restore prior autosave state after maintenance. | B7,B9 |
| MC-032 | C | Watchdog and stuck process detection | Track tick-time failure and process hang without treating watchdog shutdown as clean exit. | B7,B9 |
| MC-033 | C | Maintenance coordination | Notify reachable clients, manage drain/stop and record restart outcomes; no unsupported native scheduler assumption. | B7,B9 |
| MC-034 | K | Empty-server pause | Handle pause-when-empty settings and version-specific behavior separately from offline process state. | B5,B7 |
| MC-035 | K | Simulation scheduling | Discover tick query/rate/freeze/step/sprint capabilities and restrictions; avoid unintended simulation changes. | B9 |
| MC-036 | C | Performance observation | Collect supported server tick/CPU/heap/player observations; do not infer TPS from process CPU. | B7,B9 |
| MC-037 | K | Profiler and diagnostics | Discover JFR, debug, perf and optional JMX controls; keep diagnostic capture bounded and private. | B3,B7,B9 |
| MC-038 | C | Memory and runtime limits | Record heap and host RSS separately; preserve JVM arguments and OOM/restart evidence. | B7 |
| MC-039 | C | Storage and chunk I/O | Track region growth/free space, compression, sync writes and generation/upgrade peaks. | B3,B7 |
| MC-040 | C | Simulation and view distances | Manage separately configurable distances and verify effective application. | B7,B9 |
| MC-041 | K | World boundary and chunk loading | Discover world-size/border controls and forced chunk loading; account for persistent resource usage. | B7,B9 |
| MC-042 | K | Threading and scheduling variants | For Folia-like servers, verify region-threading and plugin compatibility instead of assuming vanilla scheduling. | B8 |
| MC-043 | C | World selection | Identify live world path and configured level name; protect against unintentionally creating another world. | B3,B7 |
| MC-044 | C | World generation | Separate seed, type, custom generator settings, structures and initial pack selection from existing-world changes. | B3,B7 |
| MC-045 | C | World storage manifest | Inventory layout by release and distribution, including all dimensions, region/entity/POI and shared metadata. | B3 |
| MC-046 | C | Player persistence | Identify UUID-keyed inventories, progression, advancements and stats in actual version-specific paths. | B3 |
| MC-047 | C | Global world state | Preserve level.dat, shared data, scoreboard, forced chunks and dimension-specific data where present. | B3 |
| MC-048 | K | Extension data stores | Identify plugin/mod config, local persistent files and external databases; include coordinated snapshots. | B8,B11 |
| MC-049 | C | Server authorization records | Preserve ops, whitelist, banned-players, banned-ips and identity cache where applicable; separate external accounts. | B7 |
| MC-050 | C | Single-writer safety | Detect active instance ownership and session locking; prevent simultaneous writes or mistaken independent copies. | B3 |
| MC-051 | C | Backup consistency | Choose quiesced capture or validated save/flush plus extension-aware snapshot; never assume file copy is consistent. | B3,B9 |
| MC-052 | C | Autosave recovery guard | Restore autosave on failure and verify prior state; never leave persistence silently disabled. | B9 |
| MC-053 | C | Backup manifests and retention | Inventory all roots, version, library/mod dependencies, hashes, backup status and storage limits. | B3 |
| MC-054 | C | Restoration validation | Restore to isolated destination, verify version, dimensions, player state and readiness before replacement. | B3 |
| MC-055 | C | Migration and rollback | Treat DataVersion and layout conversion as potentially irreversible; preserve pre-conversion image and check known incompatibilities. | B3,B5 |
| MC-056 | K | Legacy Paper world layout | Identify separate world directories versus modern dimension tree; follow documented migration direction only. | B3,B7 |
| MC-057 | C | World upgrade progress and failure | Observe upgraded world version and events; fail closed on interrupted migration or unsupported downgrade. | B3,B5 |
| MC-058 | C | Identity model migration | Account for UUID changes during auth/proxy mode changes; verify identity continuity before migrating data. | B3,B12 |
| MC-059 | C | Destructive reset | Require explicit targeted world selection and recoverable backup before reset or replacement. | B3,B9 |
| MC-060 | C | Configuration schema and precedence | Track version-specific property names, type/default/range, source, startup/live application and effective value. | B7,B14 |
| MC-061 | K | Wrapper regeneration | Inventory environment/config translation; verify whether edits persist across container restarts. | B14 |
| MC-062 | C | Game rules | Use release-specific rule identifiers, bool/integer types, range and scope; validate renamed and removed settings. | B5,B7,B9 |
| MC-063 | C | Difficulty and modes | Manage difficulty, game mode, forced mode and hardcore independently; verify consequences on live players. | B7,B9 |
| MC-064 | C | Mob and world simulation rules | Discover spawning, loot, entity behavior, block interactions, fire/weather and simulation settings. | B7,B9 |
| MC-065 | C | Combat and death rules | Discover PVP, player damage/inventory/death settings and changed property-to-rule mappings per version. | B7,B9 |
| MC-066 | C | World environment controls | Discover time/weather/world spawn, border and effects; target correct world and privilege. | B9 |
| MC-067 | C | Native administrative commands | Enumerate exact build's registered grammar, redirects and effective access; distinguish developer/integrated-only commands. | B9 |
| MC-068 | C | Privileged game actions | Separate destructive or state-mutating commands from read-only status; require target confirmation and audit. | B9 |
| MC-069 | K | Scripted command authority | Discover functions, scheduling, gamerule and command execution context; handle privilege boundaries of data packs. | B9,B10 |
| MC-070 | K | Native API version discovery | Use rpc.discover and validate exact schema/version, method signatures and transport before advertising operations. | B4,B5 |
| MC-071 | K | Native API authentication and TLS | Validate bearer token, certificates/keystore, credential precedence and origin rules; no public plaintext endpoint. | B4,B5 |
| MC-072 | K | API operations and events | Discover player/operator/allowlist/settings/rules/save/stop operations, subscriptions, errors, status heartbeats and reconnect behavior. | B4,B5 |
| MC-073 | K | RCON | Distinguish legacy optional TCP RCON and plaintext risk from management API, game traffic and UDP query; restrict access. | B7 |
| MC-074 | C | Console and logging | Separate interactive console, startup output, logs/player events and command responses; redact private content. | B7,B9 |
| MC-075 | C | Secret management | Protect management API tokens, keystore and RCON/proxy secrets; never put credentials in Git, logs or catalogues. | B4,B7 |
| MC-076 | C | Operational authorization and audit | Audit actor, target, selected release, command, result, and failure; do not assume native per-method ACL. | B4,B9 |
| MC-077 | K | Paper configuration inheritance | Resolve global, world-default and world-specific settings; retain explicitly overridden keys. | B8 |
| MC-078 | K | Bukkit/Spigot layer | Account for inherited compatibility configs, aliases, metadata/permission declarations and effective plugin settings. | B8 |
| MC-079 | K | Paper plugin lifecycle | Check API/build compatibility, local JAR provenance, plugin data and dependency order; use controlled restart rather than unsupported broad reload. | B8 |
| MC-080 | K | Plugin permissions | Distinguish built-in command nodes, plugin metadata/defaults, optional permission managers and delegated roles. | B8 |
| MC-081 | K | Fabric runtime profile | Pin game, loader, server launcher and API/mod dependencies; check client requirements separately. | B11 |
| MC-082 | K | NeoForge/Forge runtime profile | Account for installer-generated libraries and platform launch scripts/JVM args; verify exact loader/version. | B11 |
| MC-083 | K | Mod distribution and side constraints | Identify server-only, client-only and both-side modules with dependency/version ranges, checksums and licenses. | B11 |
| MC-084 | K | Modpack profile | Preserve manifests, pin versions and acquire entitled artifacts; explicitly reject unvalidated loader/plugin hybrids. | B11 |
| MC-085 | K | Mod removal and upgrade | Test registry/content and save migration on isolated copy; track missing dependencies and incompatible worlds. | B11 |
| MC-086 | K | Data pack lifecycle | Inspect enabled/disabled pack order, pack format, reload capability and validation errors; account for gameplay side effects. | B10 |
| MC-087 | K | Custom dimensions and generation | Preserve dimension namespaced keys, custom generator/datapack dependencies and world layout. | B3,B10 |
| MC-088 | K | Client resource packs | Distinguish resource presentation from packs that change world logic and executable mods. | B10 |
| MC-089 | K | Executable extension trust | Review locally acquired plugin/mod artifacts as executable code; disable unsafe automatic downloads and updates. | B8,B11 |
| MC-090 | K | Container-wrapper lifecycle | Verify persistent mounts, effective env/config, health checks, graceful signals and persistent asset boundaries for the selected image. | B14 |
| MC-091 | K | Unsupported profile detection | Reject mismatched game/client/runtime, optional APIs not present, unavailable settings and incompatible plugin/loaders. | B7,B8,B11 |
| MC-092 | C | Redistribution and portability boundary | Keep PSMS code and documentation independent of proprietary jars, client files, server content, accounts and operator data. | B1,B2 |

## Validation still needed

- On authorized exact releases, collect actual package hashes, launch help, complete generated server.properties, game rule values/types/ranges, API discovery schema and permissions; compare with pinned secondary evidence and derivative docs. Verify exact current schema and allowlist behavior; not certified here.
- Exercise native Windows and Linux hosts: start/ready/client connection, stop, startup failure, process recovery, save/backup and isolated restore, firewall and endpoint separation, TLS/auth, reconnect/event ordering; client credentials/addresses and user-specific files remain private.
- Test pre-26.1 and 26.1+ world fixtures and downstream migration paths, upgrades, interrupted conversions, full dimensions and every player/extension store; establish consistent snapshots for each profile.
- Validate every chosen optional software version, loader/mod combination, plugin, forwarding configuration and wrapper's actual configuration precedence, resource limits and failure cases. No installation or deployment performed.
- Review permitted acquisition and redistribution terms independently before public implementation; retain provenance and respect user consent.

## PSMS comparison boundary

Keep every discovery candidate and catalogue entry traceable to the cross-game comparison. Do not select a topology, runtime, API, adapter contract, deployment architecture or product-facing game promotion on the basis of this inventory. The owner-selected first integration cohort and complete design gate are unchanged.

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
