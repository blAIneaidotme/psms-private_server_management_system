# Ultima Online / ModernUO capability discovery — proposed server management requirements

**Date:** 2026-12-16  
**Status:** Independent documentary discovery; no architecture, deployment or integration selected.  
**Scope:** Self-hosted ModernUO emulator/shards; not other Ultima Online emulators, proprietary clients, assets, commercial game services or gameplay development.

## 1. Method and boundary

ModernUO is the seventh independent platform-level investigation. PSMS is an independently usable private-server management platform, not a curated game offering. Compare the complete union of the nineteen selected inventories before architecture selection. Preserve game-specific distinctions and conditional support. The owner intends to eventually operate all selected platforms, one logical deployment active at a time; other operators may run several concurrently. PSMS must operate on Linux and Windows, without assuming every managed server has native binaries for both. PS3 console clients remain a separate future consideration, not a design priority.

Upstream main revision inspected: `53f68a2620fd771a655cb0114178c32e3c447887`. The upstream GitHub repository identifies GPL-3.0; separately review code notices, dependencies, distribution obligations and rights to required game/client data before packaging. The pinned README, global.json and Directory.Build.props specify .NET 11 (SDK 11.0.100, net11.0); the public starting guide illustrates .NET 10. These are not a single certified runtime profile. Pin and check the actual intended release, build artifact and host prerequisite versions. The public configuration guide is living documentation and is not asserted to be a complete exact schema of that source revision; the pinned developer resource document has additional tuning settings.

No build, installation, runtime test, account creation, server operation, save manipulation or client connection was performed. No game files or proprietary content acquired. Basis: D = underlying fact documented or source-inspected (not verified PSMS implementation); I = inferred management requirement; P = proposed operating policy. Class: C = provisional common, O = optional reusable where validated, M = ModernUO-specific.

## 2. Independently observed operational distinctions

| Dimension | Evidence and implications |
|---|---|
| Deployment | Windows, Linux and macOS upstream build profiles; x64 and arm64 target choices, native dependencies and release-specific .NET requirements. |
| Shard/instance identity | Shard display name and separately advertised public address are not the same as actual local TCP listeners. Optional UDP ping and gateway settings are distinct capabilities. |
| Client and era | Legitimately supplied client data paths and compatible data formats are required. Expansion selection, enabled facets/maps and allowed client versions/types are related but independently configurable. Era affects default mechanics; individual feature overrides can diverge. |
| First launch and configuration | First-run prompting generates several configuration files; subsequent startup uses saved configuration. Main settings have string representations; unknown keys may be ignored. Protected-owner access rules must not be treated as ordinary account permissions. |
| Apply semantics | Most configuration changes are startup-applied; documented feature flags and throttle commands also permit runtime changes. Changes to live game behavior need actual permission and confirmation. |
| Resource demands | Core gameplay is mostly single-threaded, with parallel serialization, runtime work and storage bursts. Map caching, save size, optional prebake and connection buffers influence RAM separately from player count. |
| Save model | A world is persisted in serialized files, with entities and registered custom persistence integrated into a save pipeline. At the pinned revision, saves may pass through temporary snapshots and staged publish with a sibling completion marker; previous and incomplete directories can be set aside. A completed staged generation can supersede the main save during recovery. Filesystem and interruption tests remain necessary; code intent is not proof of power-loss atomicity. |
| Recovery and restart | Native archives/backups, retention, verification and crash guard are distinct from a tested restore. An engine restart can spawn a replacement or request an external supervisor restart via configured exit code; an ordinary stop must not be misclassified. |
| Versioning | Versioned serialization, source-generated migrations, custom content assemblies and legacy persistence migration introduce compatibility constraints. Do not assume an older build can load a newly upgraded world. |
| Administration | In-game scoped commands/targeting, console, diagnostic output, owner access protection and notification options require separate authority and exposure review. No generic REST/RCON or external metrics access established. |

## 3. Grouped candidate requirements

### Acquisition, profiles and bootstrap

| ID | Class | Basis | Candidate capability | Observable acceptance condition | Evidence |
|---|---|---|---|---|---|
| UO-01 | C | I | Build provenance | Identify source revision, release artifact, dependencies, custom content and intended deployment profile before install or upgrade; preserve the previous known-good artifact. | B1 B2 B3 |
| UO-02 | C | D | Host/runtime compatibility | Distinguish Windows, Linux and macOS host profiles and x64/arm64 targets; check actual release SDK/runtime, native libraries and OS prerequisites. Source main targets .NET 11; published docs illustrate .NET 10. | B1 B2 B3 |
| UO-03 | O | D | Build and publish modes | Represent guided setup, scripted release/debug builds and cross-compilation; identify output and build errors without reporting build success as runtime success. | B1 B2 |
| UO-04 | C | I | Independent instance locations | Resolve writable distribution, configuration, save, staging, archive, backup, log and extension paths and service identity per deployment; detect collisions and permission failures. | B1 B4 B5 B8 |
| UO-05 | M | D | First-run configuration | Detect first launch and interactive setup vs configured restart; manage data roots, listeners, shard name and expansion/map choices without inadvertently resetting established configuration. | B4 B5 |
| UO-06 | M | D | Owner bootstrap and recovery | Separate initial Owner creation from routine account creation and protected-owner policy; detect existing accounts, protect secrets and preserve intended recovery authority. | B4 B5 |
| UO-07 | C | D | Configuration validation | Handle structured JSON and string-valued settings; detect unknown keys which may be silently ignored, validate actual type/range/default and track file and revision origin. | B5 B6 |
| UO-08 | C | P | Secret and dependency handling | Keep account bootstrap, mail and webhook secrets outside published PSMS artifacts; document separately acquired binaries/assets and applicable license or entitlement review. | B1 B4 B5 |

### Shard identity, clients and connections

| ID | Class | Basis | Candidate capability | Observable acceptance condition | Evidence |
|---|---|---|---|---|---|
| UO-09 | M | D | Shard profile and advertised endpoint | Expose shard display identity and configured advertised address independently from bind address; make external address auto-detection an explicit network choice. | B4 B5 |
| UO-10 | C | D | Network bindings and isolation | Validate TCP listener addresses/ports, interface and occupancy; distinguish LAN, loopback and remote access, plus optional separate UDP ping endpoint. | B4 B5 |
| UO-11 | M | D | Authorized client data | Register and check required MUL/UOP data roots, multiple data-directory ordering, map/statics/tiledata availability and version match; missing data prevents declaring readiness. | B4 B5 |
| UO-12 | M | D | Expansion/era profile | Record original release through EJ expansion identifiers and era-dependent defaults, independent map selections and implications for gameplay and content compatibility. | B5 B7 |
| UO-13 | M | D | Map and asset formats | Account for old Trammel formats, map/statics differences, multi-component format and animation switches; reject or flag incompatible data profiles. | B5 B7 |
| UO-14 | O | D | Client version admission | Expose allowed client types, version bounds, grace windows, enforcement action and delay; observe compatibility separately from successful listening socket. | B4 B5 |
| UO-15 | O | D | Connection protocol and negotiation | Distinguish game/login encryption mode, gateway, assistant negotiation and packet diagnostic choices; do not equate client compatibility with permission to use proprietary assets. | B5 |
| UO-16 | O | D | Traffic and anti-abuse controls | Represent packet-specific throttles, staff exemptions, jitter-credit/queue and movement-rate options, runtime throttle editing and diagnostic behavior. | B5 B10 |
| UO-17 | C | I | Readiness and reachability evidence | Report process, configuration/data initialization, world load and actual permitted client login as separate states; local success cannot certify remote reachability. | B4 B8 |

### Runtime and resource management

| ID | Class | Basis | Candidate capability | Observable acceptance condition | Evidence |
|---|---|---|---|---|---|
| UO-18 | C | I | Deployment lifecycle and status | Identify starting, loading, running, pending-save, saving, disk-writing and exiting phases where observable; prevent misleading running status and unmanaged duplicate instances. | B4 B8 B9 |
| UO-19 | M | D | Main-loop capacity | Recognize predominantly single-thread game execution vs parallel save/runtime work; monitor lag, per-core performance, scheduling/CPU entitlement and idle-wait settings separately from aggregate utilization. | B9 |
| UO-20 | O | D | Memory and cache budgeting | Estimate live state, retained serialization memory, progressive map caching, pathfinding prebake and derived caches; validate peak usage with representative worlds and actual host limits. | B9 |
| UO-21 | O | D | Connection memory and limits | Account for authenticated and pre-auth buffers, pool retention, per-connection and shared growth limits; expose measured population and resource pressure when obtainable. | B9 |
| UO-22 | C | I | Storage capacity and throughput | Budget world data, temporary/staged copies, old saves, archival output and regenerable data; verify writes, available space and latency during save/archival peaks. | B5 B8 B9 |
| UO-23 | C | I | Graceful stop and restart | Distinguish ordinary shutdown and restart from force-stop; wait for final acknowledged writes or record unknown/failed consistency before stopping dependencies. | B8 B9 B11 |
| UO-24 | M | D | Supervisor restart coordination | Distinguish engine self-relaunch from configured restart exit code; external supervisor must recognize restart request versus ordinary stop and avoid orphan/duplicate processes. | B9 B11 |
| UO-25 | O | D | Crash handling | Assess CrashGuard backup/report/restart choices and automatic restart settings; record crash action failure and retry/restart outcome, rather than treating crash saves as verified recovery points. | B5 B9 B11 |
| UO-26 | C | P | Multiple isolated deployments | Allow simultaneous independently configured shards as an operator-selectable scenario; calculate combined resource exposure, port/path clashes and lifecycle isolation without imposing multi-server use on owner. | B1 B4 B5 B9 |

### Persistence, recovery and changes

| ID | Class | Basis | Candidate capability | Observable acceptance condition | Evidence |
|---|---|---|---|---|---|
| UO-27 | M | D | File-backed world persistence | Recognize serialized items, mobiles, guilds and custom system state together with account state as world-save concerns; do not assume SQL server or per-table export semantics. | B4 B8 B12 B13 |
| UO-28 | M | D | Serialization compatibility | Track entity and system persistence versions, type/field shape, dependency assemblies, migration descriptors and load ordering; validate content build against chosen save generation. | B8 B12 B13 |
| UO-29 | M | D | World-save state and workers | Support manual/scheduled saves, pending/serialization/disk-writing stages, multithreaded-save choice and asynchronous write completion; distinguish request from completed publish. | B5 B8 B9 |
| UO-30 | O | D | Autosave scheduling | Represent enablement, interval and pre-save player warning; correctly calculate cadence and identify overridden or missed saves. | B5 |
| UO-31 | M | D | Staged publish and interruption recovery | Track completed vs incomplete staging and sibling marker at examined revision; startup may promote a previously staged complete generation. Flag aside directories and incomplete state for recovery decision. | B8 |
| UO-32 | C | I | Consistent recovery point | Associate completed world generation with matching configuration, extension source/build identity, authorized asset references and independent custom state; avoid copying active mutable directories as presumed consistent backup. | B5 B8 B12 B13 |
| UO-33 | M | D | Native archive and backup choices | Distinguish save publication from archive/backup output; expose native paths, local archive mode, compression, integrity verification and actual resulting artifacts. | B5 B8 |
| UO-34 | O | D | Retention and retries | Represent archive pruning, hourly/daily/monthly retention, backup age, compression, verification and bounded retry settings; record failure and avoid uncontrolled deletion. | B5 B9 |
| UO-35 | C | I | Restore and rollback | Review staged recovery precedence before restore, preserve current world/config, restore compatible saved state in a controlled offline test, verify load/durable save and intended account/character/item data before declaring success. | B4 B8 B12 B13 |
| UO-36 | M | D | Legacy emulator migration | Distinguish legacy RunUO/ServUO account hash migration from RunUO code/persistence migration guidance; never imply every legacy save or arbitrary custom type loads directly. | B5 B12 B13 |
| UO-37 | C | I | Version update and configuration drift | Compare release/runtime, default settings, era, plugin schema and save compatibility; stage and test update with known recovery point; require compatible rollback rather than downgrade blindly. | B1 B3 B5 B12 B13 |
| UO-38 | O | I | Derived versus authoritative data | Classify regenerable pathfinding caches separately from world, credentials, custom persistence and supplied assets; verify which artifacts can actually be regenerated before excluding them from recovery. | B9 B12 B13 |

### Configuration, customization and administration

| ID | Class | Basis | Candidate capability | Observable acceptance condition | Evidence |
|---|---|---|---|---|---|
| UO-39 | O | D | Live feature flags and blocking | Track restart-applied settings separately from runtime boolean flags and selective dialog/item/skill/spell blocking; capture current effective rules and persisted override state. | B5 |
| UO-40 | O | D | Gameplay movement and progression rules | Represent movement delays, stats gain/caps, stamina and mount choices and era-dependent defaults; validate allowed values and version rather than invent universal controls. | B5 B7 |
| UO-41 | O | D | Combat and player conduct rules | Represent combat, spell restrictions, insurance, murder/bounty, theft and taming settings; record interplay with selected era. | B5 B7 |
| UO-42 | M | D | Persistent shard systems and economy | Account for configurable houses/decay, boats, vendors/trade/banking, factions, ethics, quest system, veteran rewards and test-center options; distinguish toggling a feature from modifying stored objects. | B5 B7 B12 |
| UO-43 | O | D | Skill anti-macro settings | Expose enablement, per-skill triggers, allowance, area and reset interval; distinguish anti-macro from movement and packet throttles. | B5 |
| UO-44 | O | D | Communication and community rules | Record chat, profanity policy, bulletin timing, tooltip/click and notification settings, plus server timezone; assess data/privacy implications. | B5 |
| UO-45 | O | D | Custom content and plugin management | Identify assembly search paths, compiled custom items/mobiles/systems, startup initialization and custom configuration; capture extension versions and persistence dependency. | B1 B5 B10 B12 B13 |
| UO-46 | O | D | Account admission and password security | Represent self-registration, per-IP limit, optional in-game password change, supported password hash configuration and legacy upgrade; mask account data and verify protected-owner exceptions separately. | B4 B5 |
| UO-47 | O | D | Staff authority and scoped commands | Record access levels, command registration, prefix, targeting and object-property read/write scope; distinguish in-game staff authority from OS/process authority. | B5 B10 B12 |
| UO-48 | C | P | Destructive and privileged operation boundaries | Require operator intent, exact target, impact disclosure and recovery prerequisites for destructive world/account actions; log outcomes without storing plaintext passwords or sensitive player records. | B8 B10 B12 |
| UO-49 | O | D | Diagnostics, crash and support notifications | Assess console/server logs, debug and packet traces, SMTP crash/support reports and webhook notifications; restrain sensitive trace exposure and external destination changes. | B4 B5 B9 |
| UO-50 | O | I | Administration transport and capability discovery | Inventory console and in-game command surfaces by build and permission; only expose verified commands and status mechanisms; mark remote administration/API or metrics unavailable/unknown until supported by evidence. | B4 B9 B10 B11 |

## 4. Practical option coverage and follow-up boundaries

| Family | Reviewed choices and evidence boundary |
|---|---|
| Configuration surfaces | Main JSON (assemblies, data directories, listeners, settings), expansions/maps, per-skill anti-macro, email/support, owner access, packet throttles, feature flags and custom JSON. Validate each key, parsing range, default, precedence and apply mechanism against the selected build. |
| Network and clients | Bind vs advertise, connectivity tests, optional ping and gateway, encryption profiles, assistant negotiation, version/type/leniency restrictions, packet and movement throttling, diagnostic paths; no external reachability guarantee. |
| World rules | Era, facets, map/client-data formats, movement/stats/stamina/combat, murder/theft/taming, economy, housing, vendor/trade/bank access, quests/factions/ethics/rewards, chat and other options. Compare reusable concepts without turning every game mechanic into a common mandatory setting. |
| Lifecycle and performance | Startup/load/save/publish/stop/restart, crash handling, supervisor exit codes, runtime wait/backoff and per-core performance, worker count, memory, buffering, cache and storage peaks; measure using target scenarios. |
| Persistence and migration | Stock entity and custom persistence, versioned types, staged generation/marker/aside directories, archive retention, verification and restart recovery, explicit restore and legacy migration. Verify installed release's actual structure, accounts and custom state locations, time/downtime semantics, production migration and rollback constraints. |
| Administration and extensions | In-game command, permission and targeting families, plugin builds and custom state; enumerate installed commands, actual roles, supported renderers/transports, live vs restart scope, logging and data exposure per version. No presumed remote API. |

Remaining verification: select representative release(s), enumerate effective settings and built-in/extension commands and role scopes from that actual build; inspect stock account and custom persistence file layouts; test first and subsequent startup, authorized local/remote client compatibility, feature and throttle changes, save/restore across interruption and filesystem boundaries, archive corruption/retry/pruning, deliberate restore with staged state, crash guard and supervised restarts on Linux and Windows. Measure load, world size, client concurrency and backup throughput; evaluate access/privacy and licensing obligations; independently investigate any third-party service, client variant or extension before calling it supported. This is a grouped requirements pass, not a claim that every raw option has been exhaustively tested or that an integration exists.

## 5. Evidence register

- **B1:** [Pinned upstream README](https://github.com/modernuo/ModernUO/blob/53f68a2620fd771a655cb0114178c32e3c447887/README.md) and [repository](https://github.com/modernuo/ModernUO) — emulator identity, upstream license designation, build profiles, dependencies and deployment guidance.
- **B2:** [Installation](https://modernuo.com/docs/getting-started/installation/) and [build guide](https://modernuo.com/docs/getting-started/building/) — guided/manual build and target profiles.
- **B3:** [SDK pin](https://github.com/modernuo/ModernUO/blob/53f68a2620fd771a655cb0114178c32e3c447887/global.json) and [target framework](https://github.com/modernuo/ModernUO/blob/53f68a2620fd771a655cb0114178c32e3c447887/Directory.Build.props) — main revision runtime/build requirements.
- **B4:** [Starting the server](https://modernuo.com/docs/getting-started/starting/) — first-run prompts, configuration persistence, connection and troubleshooting examples.
- **B5:** [Configuration reference](https://modernuo.com/docs/getting-started/configuration/) — all reviewed option-family headings, defaults and documented apply differences, not proof of version-exact completeness.
- **B6:** [Config directory source](https://github.com/modernuo/ModernUO/tree/53f68a2620fd771a655cb0114178c32e3c447887/Projects/Server/Configuration) — implementation directory observed; exact per-key parsing and validation are follow-up.
- **B7:** [Era and expansions](https://modernuo.com/docs/development/era-and-expansions/) — era profile and mechanics-dependent conditions.
- **B8:** [World implementation](https://github.com/modernuo/ModernUO/blob/53f68a2620fd771a655cb0114178c32e3c447887/Projects/Server/World/World.cs) — lifecycle phases, persistence path configuration, world load, staged-save marker, publish and recovery, waiting for disk write.
- **B9:** [Pinned server requirements](https://github.com/modernuo/ModernUO/blob/53f68a2620fd771a655cb0114178c32e3c447887/dev-docs/server-requirements.md) — CPU, memory, network buffer, storage, OS, supervisor restart and tuning considerations.
- **B10:** [Commands and targeting](https://modernuo.com/docs/development/commands-and-targeting/) — command initialization, permission levels and targeting.
- **B11:** [Pinned shutdown routing](https://github.com/modernuo/ModernUO/blob/53f68a2620fd771a655cb0114178c32e3c447887/Projects/Server/ShutdownRouting.cs) — startup, running loop, termination and crash-path distinctions. Actual platform-specific signal lifecycle needs tests.
- **B12:** [Pinned serialization developer guide](https://github.com/modernuo/ModernUO/blob/53f68a2620fd771a655cb0114178c32e3c447887/dev-docs/serialization.md) and [public serialization guide](https://modernuo.com/docs/development/serialization/) — versioned entity data, custom persistence and migration constraints.
- **B13:** [Pinned RunUO migration documentation](https://github.com/modernuo/ModernUO/tree/53f68a2620fd771a655cb0114178c32e3c447887/dev-docs/runuo-migration-docs) and [persistence migration](https://github.com/modernuo/ModernUO/blob/53f68a2620fd771a655cb0114178c32e3c447887/dev-docs/runuo-migration-docs/08-persistence.md) — custom persistence migration, not universal drop-in conversion.

Project context: [Platform Discovery Register](PLATFORM-DISCOVERY-REGISTER.md) and the six earlier independent inventories.

**Discovery result:** 50 grouped candidate capabilities (15 common, 20 optional reusable, 15 ModernUO-specific). Seven of nineteen selected inventories with 300 cumulative candidates before comparative analysis; twelve pending. Next recommended independent discovery: Asheron's Call / ACEmulator. No design or implementation selected.
