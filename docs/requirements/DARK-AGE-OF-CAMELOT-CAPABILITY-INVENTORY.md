# Dark Age of Camelot — independent capability inventory

**Date:** 2026-12-18  
**Status:** Documentary discovery complete; candidate requirements, no architecture, implementation, deployment, compatibility certification or content redistribution authorized.  
**Scope:** One owner-selected game family, two separately pinned emulator implementation profiles: Dawn of Light (DOLSharp) and OpenDAoC. Neither is selected as the PSMS implementation. One logical deployment may serve multiple in-world realms; the owner plans one active game deployment personally, while independent operators may run multiple. Management on Linux and Windows is a platform requirement, not proof that each emulator build is tested on both.

## Independent discovery findings

DOLSharp and OpenDAoC are related server emulators, not interchangeable distributions. The pinned DOLSharp project targets .NET 10; the pinned OpenDAoC server targets .NET 11 and documents a classic 1.65 gameplay-era goal, distinct from its newer client revisions. Its modern game loop, Atlas-derived features, metrics, API and additional persistence records introduce conditional capabilities. The source trees provide relational data-model, XML and database-backed property declarations, game-command privilege declarations, and optional components. Neither source tree alone proves a playable world dataset, compatible client installation, authorized assets, a running server, or interoperable saves.

A central finding is that the bootstrap XML is **not** the complete settings model. The server registers DB-backed properties and may initialize missing rows. Properties can be refreshed, but the presence of a key/refresh operation does not establish live application. The world has relational durable state, including characters, inventories, guilds, housing and realm-war content. Restoration must preserve related records and authoritative configuration together. The optional OpenDAoC API is not a generic RCON service; some sensitive control paths embed credentials in request URLs. A secure, scoped access boundary is a requirement candidate, not a selected architecture.

See [configuration catalogue](DARK-AGE-OF-CAMELOT-CONFIGURATION-CATALOGUE.md) and per-profile source declaration indexes for exact version evidence and limitations. Sources include pinned upstream code, not historical wiki assertions alone.

## Candidate capability groups

Each row is a candidate for the later full cross-game comparison. Requirements describe questions and observable outcomes to retain, not guaranteed native functionality or a chosen shared design. Conditional features and unknowns must remain traceable. Do not infer supported operations from candidate names.

### Distribution, compatibility and identity

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| DAOC-001 | Acquisition provenance | Identify emulator repository, exact commit/tag, acquisition URL, release metadata, checksum and source/binary origin. |
| DAOC-002 | Build reproducibility | Record SDK, NuGet dependencies, target framework, architecture, build configuration and reproducible inputs separately for each implementation. |
| DAOC-003 | Runtime prerequisites | Discover installed runtime, OS/CPU compatibility, apphost versus DLL entry point and required libraries; validate Windows and Linux independently. |
| DAOC-004 | Container distribution | Identify pinned image digest, runtime base, container entrypoint and persistent mount dependencies; never treat a mutable latest tag as immutable. |
| DAOC-005 | Offline acquisition | Preserve verified installers, dependencies, authorized seed packages and runtime caches outside the product repository for disconnected provisioning. |
| DAOC-006 | Release lifecycle | Distinguish upstream release artifacts from source-only tags and from a locally tested build; permit pinned deployment and upgrade planning. |
| DAOC-007 | Client protocol | Track compatible client revision, packet/authentication features and configured min/max version independently of gameplay era. |
| DAOC-008 | Gameplay/content era | Describe era, content rules, world seed, maps and server-side implementation separately from the client executable version. |
| DAOC-009 | Third-party content rights | Maintain provenance and permission boundaries for client installs, seed datasets, maps, patch files, names and assets; do not bundle proprietary content. |
| DAOC-010 | Licenses | Record emulator, optional components, seed/data and redistribution obligations separately; require license review before publishing a distribution. |
| DAOC-011 | Implementation identity | Treat DOLSharp and OpenDAoC as alternate profiles of the same game family; do not infer cross-fork compatibility. |
| DAOC-012 | Host capability | Measure actual CPU, RAM, storage, runtime, network and dependent services at representative population; record limits and untested platforms. |

### Topology, networking and lifecycle

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| DAOC-013 | Logical deployment | Model a game-world service and its selected database, optional companion services, content and configuration as one independently managed deployment. |
| DAOC-014 | Realm semantics | Distinguish Albion/Midgard/Hibernia game factions sharing a logical world from separately deployable worlds or operator-defined shards. |
| DAOC-015 | Service dependencies | Track database availability, connection identity and startup readiness separately from process existence. |
| DAOC-016 | Endpoint roles | Discover TCP game listener, UDP listener, configured region address/port and optional companion/API endpoints; verify actual binds. |
| DAOC-017 | Network bind identity | Separate bind IP from advertised/external IP and outgoing UDP endpoint; validate multi-interface and NAT behavior. |
| DAOC-018 | Port allocation | Detect TCP/UDP conflicts across independent deployments/hosts; avoid assuming identical numerical ports imply the same protocol. |
| DAOC-019 | Exposure controls | Make automatic router discovery/UPnP and external exposure an explicit reviewed choice; inspect constructor defaults and effective configuration. |
| DAOC-020 | Reachability | Validate permitted LAN and remote client connectivity independently of DNS, external directory listing or UDP availability. |
| DAOC-021 | Process startup | Record actual executable/DLL, working directory, arguments, config path and service supervisor; validate both native platforms and container profile. |
| DAOC-022 | Phased startup | Distinguish dependency readiness, database object registration, script compilation, world/region loading, socket bind and client-ready state. |
| DAOC-023 | Readiness verification | Require successful profile-correct login and world entry in addition to a process or open socket; distinguish stale API signals. |
| DAOC-024 | Graceful shutdown | Provide profile-specific stop action with save/drain semantics; distinguish graceful shutdown, failure, timeout and force termination. |
| DAOC-025 | Scheduled shutdown | Discover native scheduled shutdown/restart and cancellation support and reconcile with external scheduling; avoid duplicate timers. |
| DAOC-026 | Recovery startup | After interruption, classify prior termination, database state and incomplete startup; verify consistency before re-admission. |
| DAOC-027 | Single versus concurrent operation | Accommodate user's single active logical deployment and other operators' concurrent independent instances; isolate paths, DB names and endpoint allocation. |
| DAOC-028 | Uptime and maintenance | Track actual uptime, maintenance windows, restart reasons and independently observed status; do not infer restart solely from log lines. |

### Configuration and rules

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| DAOC-029 | Configuration authority | Keep XML bootstrap, DB-backed ServerProperty values, environment-generated configuration, script logic and inferred defaults separately identifiable. |
| DAOC-030 | Native XML schema | Discover literal read/write keys, types, defaults, required fields, precedence, unknown keys and read-only serialization gaps per profile. |
| DAOC-031 | XML preservation | Retain comments/unknown keys and original files during changes; verify effective reload and avoid loss through native writers. |
| DAOC-032 | Database connection settings | Select only supported database engine/factory paths, access, host and secret reference; validate missing DBType behavior rather than trust enum labels. |
| DAOC-033 | DB-backed property schema | Discover exact category/key/type/member identifiers of server property declarations; preserve unknown/custom rows. |
| DAOC-034 | Property initialization | Distinguish declared default, inserted missing row, stored override and effective reflected value; observe startup initialization. |
| DAOC-035 | Property refresh | Record available refresh/reload action and distinguish read-back from subsystem application; classify restart-required and unverified fields. |
| DAOC-036 | Configuration validation | Validate type, allowed values, dependencies, unit, range and fork-specific semantics before write; do not invent constraints. |
| DAOC-037 | Safe changes and audit | Preview authoritative location and impact; back up relevant records/config; verify effective value and record actor/result. |
| DAOC-038 | Ruleset choice | Discover enumerated game modes versus actual implemented rules classes; validate normal/PvE/PvP and other enum entries separately. |
| DAOC-039 | Player admission limits | Discover max clients, account creation, capacity/queue rules and their differences; avoid conflating process capacity with faction caps. |
| DAOC-040 | World and region rules | Capture region, zone, instances, movement, world limits and map behavior settings and dependencies. |
| DAOC-041 | Progression rates | Inventory experience, realm progression, skill, drop and currency rates without choosing gameplay balance defaults. |
| DAOC-042 | NPC and combat settings | Discover configurable NPC, respawn, encounter, PvE, PvP and spell/class mechanics controls; preserve game-specific category boundaries. |
| DAOC-043 | Realm warfare | Discover keep, battleground, relic and realm-war rules, ownership and restrictions; distinguish world operations from individual player actions. |
| DAOC-044 | Housing and economy | Discover housing, trading, merchant, crafting and salvage settings and associated persistence. |
| DAOC-045 | Guild and social rules | Discover guild, alliances, ranks and realm affiliation settings; preserve profile-dependent restrictions. |
| DAOC-046 | Quest and event configuration | Discover quest, task, seasonal event and optional automation settings; verify supported event schedule and scripts. |
| DAOC-047 | Logging and diagnostics settings | Discover log config, log categories, verbosity, security/audit logs and fork-specific diagnostic keys. |
| DAOC-048 | Feature conditionals | Record optional features (Atlas API, metrics, Discord, Atlas-specific mechanics, controls automation, etc.) as conditional profile capabilities. |
| DAOC-049 | Configuration evolution | Compare source identifiers by revision and fork; never automatically transfer values by matching names alone. |

### Accounts, admission and authority

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| DAOC-050 | Account storage | Discover account identity records and associated character relationships separately from external/community identity. |
| DAOC-051 | Admission policy | Discover both bootstrap automatic account creation and DB-backed creation control; verify precedence, limits and default behavior. |
| DAOC-052 | Authentication compatibility | Verify supported client login mechanism and stored account credential format per build; never export hashes or secrets. |
| DAOC-053 | Privileged roles | Discover Player/GM/Admin privilege declarations and actual enforcement; retain exact capability scope and role differences. |
| DAOC-054 | Staff account provisioning | Identify authorized creation/promotion path and validate least privilege; avoid default global administrator access. |
| DAOC-055 | Name and identity constraints | Discover invalid-name file, account/character naming checks and name collision behavior per active profile. |
| DAOC-056 | IP/access restrictions | Identify persistent ban records, login and access checks, network restrictions and conditional staff exceptions; audit changes. |
| DAOC-057 | Moderation operations | Discover inspect, warn, appeal, mute/ban and reversal where actually implemented; verify permissions and outcomes by action. |
| DAOC-058 | Player privacy | Protect player names, IPs, account metadata, progression and logs; scope access and public exposure by data category. |
| DAOC-059 | Optional linked identity | Identify OpenDAoC optional Discord-account linkage and independent account manager requirements; verify failure/revocation cases. |
| DAOC-060 | Companion authentication | Track optional web account manager identity provider, database grants, secrets and lifecycle independently; no requirement for every profile. |
| DAOC-061 | Authentication isolation | Separate player, staff, database, service API and PSMS operator credentials; plan credential rotation without runtime assumptions. |

### World and durable state

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| DAOC-062 | Database engine semantics | Test MySQL and SQLite paths independently; require validated database file or external DB snapshot rather than assuming interchangeable SQL. |
| DAOC-063 | Database provisioning | Identify authoritative world dataset and schema, independent server model, seed version and initialization path; distinguish dummy/empty DB from playable world. |
| DAOC-064 | Schema registration | Record automatic model/table registration and schema migration behavior; identify pending failures and preserve schema version evidence. |
| DAOC-065 | Account and character state | Capture account, character, character backup and associated account/custom parameter records as linked state. |
| DAOC-066 | Inventory and items | Capture inventory, item template, unique items, crafted items and artifact relationships; distinguish mutable player state from reusable content. |
| DAOC-067 | Account-wide economy | Discover fork-specific account money and crafting records; distinguish per-account and per-character state and migration constraints. |
| DAOC-068 | Quest/progression state | Capture native quest, data quest, task, master-level, reward, spell, specialization and association data as applicable. |
| DAOC-069 | Housing persistence | Capture houses, permissions, indoor/outdoor items, hook points and consignment merchant state with relational integrity. |
| DAOC-070 | Social state | Capture guild, guild rank, alliances and memberships alongside accounts/characters; avoid partial rollback corruption. |
| DAOC-071 | Realm-war state | Capture keeps, components, doors, ownership, relics and capture logs; verify actual authoritative state fields and restore behavior. |
| DAOC-072 | World object content | Identify region/zone, NPC templates, mob paths, teleport, path points, world objects and instance data; separate seed replacement from runtime objects. |
| DAOC-073 | Persistent player services | Discover player boats, active effects, bind points, gravestones and other profile-specific records; test save and restore boundaries. |
| DAOC-074 | Localization | Identify language tables/files, localized world objects, messages, language-specific data and fallback behavior. |
| DAOC-075 | Economy and drop content | Discover loot tables, merchants, drop templates, crafting/salvage and associated item relationships; assess customization migration. |
| DAOC-076 | Operational records | Capture audit, appeals, bug reports, server stats, news, ban and PvP tracking where present; identify retention and privacy limits. |
| DAOC-077 | Database autosave | Record interval units, timer behavior, final save and affected state; distinguish autosave from external backups. |
| DAOC-078 | Consistency boundaries | Define coordinated database/world/configuration and asset snapshot requirements; identify concurrent write and cross-table integrity issues. |
| DAOC-079 | Backup inventory | Include config, database, world seed/version markers, scripts, required authorized assets, log/audit policy and companion data when needed. |
| DAOC-080 | Restore verification | Restore into isolated deployment with matching fork/runtime/schema; verify account relationships, character/world entry, realm and item state. |
| DAOC-081 | Migration and rollback | Test version/fork migrations on copies; preserve source DB and build, record irreversible schema/data conversions and rollback conditions. |
| DAOC-082 | Fresh world/reset | Distinguish new world, selective data reset and preservation of account/character data; require explicit authorization and dependency review. |
| DAOC-083 | Database maintenance | Identify supported repair, indexing, stats and storage health procedures and backup needs; do not expose arbitrary SQL as routine player management. |

### Administration and extensions

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| DAOC-084 | Command discovery | Inventory native literal command names and aliases, source path and declared privilege; runtime registration and actual syntax require validation. |
| DAOC-085 | Command authority | Distinguish local server console, authenticated in-game commands, startup actions, optional API and external wrapper; no assumed universal RCON. |
| DAOC-086 | Command inputs | Validate argument grammar, target selectors, result/error output and context requirements per build; don't automatically invoke commands. |
| DAOC-087 | Live operator actions | Identify save, refresh, reload, status and maintenance command leads; classify whether changes are live, delayed, destructive or restart-bound. |
| DAOC-088 | GM world operations | Discover spawn, NPC, item, quest, region/teleport, housing, keep/relic and world editing commands with scope and privileged confirmation. |
| DAOC-089 | Player-support operations | Discover player inspection, account management, support appeals, guild and character operations; verify audit and access constraints. |
| DAOC-090 | Dangerous developer commands | Identify benchmark, debug, arbitrary script/SQL or bulk mutation leads if available; isolate developer-only scope and never expose by default. |
| DAOC-091 | Script compilation | Discover script directories/assemblies, compilation toggle, target, dependencies, startup failure and registration behavior. |
| DAOC-092 | Script trust | Treat server-side scripts and extensions as executable code; provenance, review, version pinning, privileges and isolation require explicit consideration. |
| DAOC-093 | Custom content lifecycle | Preserve modified script/data manifests, migration, validation, compatibility, rollback and separation from upstream and proprietary content. |
| DAOC-094 | Runtime extension registration | Discover conditional commands, scripts and data-model registration; don't assert declarative index equals active surface. |
| DAOC-095 | Asset dependencies | Record server pathing, world/map/region resources and client-side matching requirements; no redistribution assumptions. |
| DAOC-096 | Sandbox/test profile | Distinguish DOL sandbox script that grants all player admin from production configurations; prevent accidental exposure. |
| DAOC-097 | Dedicated testing | Verify first login, world entry, admin permissions, realm affiliation, persistence, graceful stop and restore against pinned profile. |

### Observability, optional services and secure operation

| ID | Candidate scope | Requirement / evidence to validate |
|---|---|---|
| DAOC-098 | Local observability | Capture logs, startup phases, error codes, save status, resource counters and legitimate operator access; redact credentials and sensitive identity. |
| DAOC-099 | Realm/player statistics | Discover available online population, realm and guild statistics, leaderboard and server metrics; distinguish current versus cached observations. |
| DAOC-100 | Optional API identity | Identify OpenDAoC Atlas API toggle, bind/listener and exact mapped routes; no API inference for DOLSharp without evidence. |
| DAOC-101 | API read scope | Validate reads, data privacy, pagination/limits, cache behavior and missing/error semantics; restrict access even if native reads lack explicit authentication. |
| DAOC-102 | API control scope | Treat password-bearing query-client and shutdown routes as sensitive, not ordinary public monitoring; require secure mediation and no password URL logging. |
| DAOC-103 | API schema evolution | Compare native route source and shipped Swagger; record mismatches and test correct build; don't infer schema from stale docs. |
| DAOC-104 | Metrics collection | Discover OpenDAoC optional OTLP export, endpoint/interval parsing and failure behaviors; distinguish app metrics from process and client readiness. |
| DAOC-105 | Optional Discord services | Assess notification, linked-account requirement and external service configuration separately; preserve offline operation where supported. |
| DAOC-106 | Queue/patch/launcher leads | Record optional queue integration, separately distributed account manager/launcher and client handshake leads; validate source, status and licensing before considering support. |
| DAOC-107 | Container bootstrap | Discover environment-derived config, database initialization and restart behavior; preserve overrides, mount identity, order and secrets; verify generated files. |
| DAOC-108 | Resource and performance | Measure region/world loading, tick/game loop, DB writes, log/disk growth and population load; observe OpenDAoC vs DOL differences. |
| DAOC-109 | Operator distribution | Support an independently operated Windows/Linux management surface while respecting each game host's actual runtime limitations. |
| DAOC-110 | Evidence and support state | Distinguish source/declaration, documentation, installed package, runtime operation and verified integration; record missing tests and version drift. |

**Total: 110 grouped capability candidates.** Raw field/command/model/route declaration counts in the catalogue are evidence, not additional grouped requirements.

## Deferred validation and design gate

- Neither emulator, database, container, companion service or client was installed or started in this discovery. No host sizing, login, world entry, actual command authority, actual database schema, backup or restore tests were run.
- Validate upstream release artifact compatibility, exact platform/runtime support and the selected client protocol with an authorized installation; independently obtain applicable permission for client/seed/assets. Do not distribute game content, private records, passwords, or copied upstream implementation code with PSMS.
- Confirm database migrations, effective native option constraints and the active command/API surfaces in a disposable controlled environment before integration. Test persistent state with sample non-production data.
- No common architecture, adapter contract, UI, deployment/hosting assignment, version choice, operational policy or first implementation order within the AzerothCore + LandSandBoat cohort is approved by this research.
- Carry these original requirement IDs, distinctions and unresolved questions into the comparison of all selected games, before proposing the architecture.
