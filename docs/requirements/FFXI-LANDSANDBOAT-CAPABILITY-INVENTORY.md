# Final Fantasy XI / LandSandBoat capability discovery — proposed server management requirements

**Date:** 2026-12-16  
**Status:** Independent discovery draft; no implementation, deployment, hosting profile, architecture or adapter contract selected.  
**Scope:** Independently operated, self-hosted LandSandBoat server emulator instances for Final Fantasy XI (FFXI), including supported source-build and upstream image profiles. Retail service management, proprietary client distribution, alternative emulators, and gameplay-development work are outside scope.

## 1. Discovery method and boundary

The owner selected FFXI as the fourth platform for independent PSMS management requirements discovery and specified that other users must be able to obtain PSMS through the project's GitHub repository and run it on their own hardware. LandSandBoat is investigated as the candidate upstream server project; PSMS does not claim ownership of the emulator or the game. It will not select a design by adapting a historical AzerothCore implementation to every game.

No user-owned FFXI installation, gameplay support, account data, host configuration, build, image, networking profile, client or operational environment was inspected. No game or server assets were downloaded, installed or executed. The candidate outcomes below are based on upstream documentation/source observations, not deployment acceptance. Confirm applicable terms, upstream licensing obligations and distribution rights before any integration or packaging; the GPL-3.0 license identified for LandSandBoat does not itself authorize redistribution of separately owned game content. The PSMS license and distribution mechanism are unselected.

Classification for later comparison:
- **C:** candidate game-independent management capability.
- **O:** optional reusable capability, only where supported and validated.
- **L:** LandSandBoat-specific capability, boundary or operational rule.
- **Basis:** D = underlying feature/fact documented; I = inferred management outcome; P = proposed policy requiring review.

## 2. Independently observed deployment and operational distinctions

| Dimension | Evidence and management implications |
|---|---|
| Upstream | LandSandBoat is an independently developed open-source FFXI emulator; its repository identifies GPL-3.0. PSMS should manage a separately acquired, attributable version rather than assume authority over the game or emulator project. |
| Deployment profiles | Upstream quick start covers native build prerequisites on supported systems. Its maintained Docker documentation describes published Linux images, including amd64 and ARM variants, and a separate navigation-data image; these are candidate profiles, not verified device compatibility. |
| Database | MariaDB is a documented dependency; upstream container does not bundle a configured database. Database initialization/migration and service readiness are distinct operations. |
| Service topology | The current quick-start enumerates connect, world, search, profile and map executables, documenting multiple map processes for distinct zone ports and map startup after supporting services. Older content and even the quick-start's prose count are inconsistent with the latest enumerated list; detect services from the chosen revision rather than enforce a historical count. |
| Zone routing | The database's zone settings map zones to an IP/port. Upstream warns that ordinary imports may replace advertised zone addresses; preserve intent and validate routing after maintenance. Disabled zones, multiple-map assignment and client-reachable addresses require different checks from process health. |
| Settings | Lua override files and defaults are distinct, and container environments can set supported overrides. Inspect effective values and required restart/apply boundaries. |
| Update model | Source/image, build, database imports/migrations, local module changes and expected client version can change together. dbtool offers maintenance and backups, with protected tables/configurable scope; inspect the actual version and effective options. |
| Persistent state | Local accounts, characters, inventories and other economy/game state need explicit preservation. Define replaceable upstream content and operator customization separately. A partial database backup is not a full recovery package. |
| Administrative surface | Upstream documents dbtool and GM facilities; an optional world HTTP interface is mentioned in the maintained image reference. Validate availability and authorization before representing these as management actions. |
| Extensions | Upstream documents C++, Lua and SQL module phases with different lifecycle requirements. Navigation/collision data is an additional deployment consideration. |
| Client compatibility | Client setup is separate from emulator deployment; the selected client version and local account requirements must be verified with a permitted client. Do not promise retail feature parity: upstream FAQ states that its older completeness reference is no longer maintained. |

Sources B1–B11. Docker, native Linux and ARM support documentation does not establish compatibility with any current PSMS target machine, operating system, device or resource envelope. Do not treat upstream illustrative environment variables, ports, credentials or deployment examples as prescribed PSMS defaults.

## 3. Acquisition, deployment and configuration

| ID | Class | Basis | Candidate capability | Observable acceptance outcome | Evidence |
|---|---|---|---|---|---|
| FFXI-01 | C | D/I | Distribution and instance identity | Identify upstream repository, revision or released image digest, source submodules where applicable, build profile, installed components, user-owned instance and provenance; fail clearly for mismatched products or incomplete acquisition. | B1, B2, B3 |
| FFXI-02 | C | D/I | Host and build prerequisites | Validate host OS/architecture, compiler, CMake, Python and database requirements for the selected upstream revision; distinguish build-time and runtime dependencies and measure capacity on target equipment. | B2, B3 |
| FFXI-03 | O | D/I | Source and image acquisition alternatives | Where supported, distinguish a reproducible source build from an upstream published container image and verify selected architecture, digest, dependency versions and provenance. Never silently substitute one runtime for another. | B2, B3 |
| FFXI-04 | C | I | Independent instance inventory | Discover or register installation, configuration, database identity, service set, content, log paths and owners; demonstrate that a second independent installation cannot accidentally use the first one's data or credentials. | B2, B3 |
| FFXI-05 | C | I/P | Installability and local configuration | Allow a new operator to select local paths, host, storage, instance names, network scope and supported deployment profile without depending on the PSMS author's setup. Verify a clean deployment recipe with sanitized examples. | B2, B3; owner distribution direction |
| FFXI-06 | C | D/I | Private credentials and service ownership | Separate application/DB, PSMS operator and local player credentials; use only necessary permissions and redacted diagnostics, and never publish secrets in repo or release bundles. Database authentication works under the actual configured service identity. | B2, B3 |
| FFXI-07 | C | D/I | Endpoint and reachability inventory | Resolve game-related, database, internal coordination and optional management/API endpoints; identify bindings, protocols, collisions and intended LAN/VPN/internet access. Validate actual routing rather than blindly adopting example ports. | B2, B3, B4 |
| FFXI-08 | L | D/I | Database bootstrap and configuration preparation | Recognize an uninitialized LandSandBoat schema; prepare reviewed database identity, required encoding/SQL settings and dbtool configuration; distinguish creating a new instance from updating/importing an existing one and verify initialization without data loss. | B2, B5 |
| FFXI-09 | L | D/I | Lua settings precedence | Discover local overrides versus upstream defaults and supported environment overrides; validate effective settings, restart requirement and unmanaged keys. Editing the default template alone must not be reported as a live configuration change. | B3, B4 |
| FFXI-10 | O | D/I | Operator-controlled game presets | Allow export/import of reviewed non-secret settings for rules and custom configurations with compatibility validation and effective-setting verification; keep gameplay design and balance decisions separate from PSMS. | B4, B6 |

## 4. Service and zone operations

| ID | Class | Basis | Candidate capability | Observable acceptance outcome | Evidence |
|---|---|---|---|---|---|
| FFXI-11 | L | D/I | Service-role inventory | Identify connect, world, search, profile and map services where present in the selected revision; include external database and other dependencies. Detect actual expected executables rather than assuming a fixed service count or copying AzerothCore roles. | B2, B3, B7 |
| FFXI-12 | C | D/I | Dependency readiness | Validate prerequisites and dependency health separately from process presence. Distinguish database reachable/schema-compatible from merely running; start map services only when their selected release dependencies are ready. | B2, B3, B7 |
| FFXI-13 | C | I | Scoped lifecycle orchestration | Start, stop or restart the selected installation or safe service subset only; preview dependent services and affected players and verify results including partial failure. Avoid treating every component as independently restartable. | B2, B7 |
| FFXI-14 | L | D/I | Zone-to-map assignment | Read and validate zone identifiers, enabled/disabled semantics, zone-specific endpoint assignments and map process responsibilities against the selected release. Distinguish zones from independent installations or complete worlds. | B2, B4, B8 |
| FFXI-15 | L | D/I | Multiple map processes and routing | Recognize a topology with more than one map process or endpoint and verify correct zone ownership and client handoff when supported. Require explicit topology approval; neither horizontal multi-host scaling nor seamless failover is asserted. | B2, B8 |
| FFXI-16 | L | D/I | Advertised zone addresses | Distinguish internal bind address from the address the client must reach; verify intended local/network access and all enabled zone mappings. Retain reproducible address overrides and invalidate readiness when endpoint settings do not match reality. | B4, B8 |
| FFXI-17 | L | D/I | Post-update zone route preservation | Identify zone settings as potentially replaced by database imports; preserve explicit local routing intent, reapply only approved overrides using a verified method and test affected routes after the update. Refuse to report ready if advertised routes are incorrect. | B4, B5, B8 |
| FFXI-18 | C | I | Layered service and game readiness | Report per-process, database, inter-service and intended player-access states separately; a healthy process or successful login alone cannot certify an accessible world. Mark untested/unknown observations explicitly. | B2, B3, B4 |
| FFXI-19 | O | I | Zone/player occupancy visibility | Where authorized and supported, report fresh occupancy/session observations at the relevant service/zone scope, avoiding unnecessary player identity disclosure; use unknown rather than infer presence from process uptime. | B2, B8 |
| FFXI-20 | O | I/P | Maintenance with active users | Support owner-defined notice, deferral, drain and forced-interruption rules using verified player/zone-session observations; distinguish scheduled task, execution and service restoration. | B2, B4 |
| FFXI-21 | C | I/P | Controlled shutdown and restart | Use release-validated graceful procedures, establish evidence of exit and persistence, apply approved escalation only if required, and avoid interrupting unrelated installations or the shared database unnecessarily. | B2, B3 |
| FFXI-22 | O | I/P | Failure recovery and bounded restart | Detect unexpected exits and identify failed dependency or affected roles/zones; preserve diagnostics, bound retry attempts and prevent repeated starts against an incompatible schema or misconfigured routing. | B2, B7 |
| FFXI-23 | C | D/I | Service logs and diagnostics | Locate logs/crash evidence for selected services, timestamp and retain appropriate diagnostic data, correlate incidents across roles, and redact credentials/player data in any export. Distinguish errors, warnings and unobserved state. | B2, B7 |
| FFXI-24 | O | D/I | Optional native interface discovery | Detect a documented optional world HTTP interface or other supported administrative facility, verify scope, authentication and version before enabling any use; no assumption of universal RCON, WebAdmin or remote write access. | B3, B7 |

## 5. Updates, database state and recovery

| ID | Class | Basis | Candidate capability | Observable acceptance outcome | Evidence |
|---|---|---|---|---|---|
| FFXI-25 | C | D/I | Versioned source/build and update preparation | Check upstream revision and build prerequisites, stage pinned code/submodule changes or image and verify build result separately from running services; preserve local changes and avoid resolving merge conflicts or replacing binaries without approval. | B2, B3, B6 |
| FFXI-26 | L | D/I | dbtool update and migration plan | Distinguish its normal/express/full update and schema migration paths as available in the installed revision; identify state and import scope, backup options, target client changes, maintenance requirements and potential effects. No blind execution of interactive reset or update menus. | B2, B5, B9 |
| FFXI-27 | L | D/I | Protected versus replaceable tables | Inspect the actual dbtool configuration and classify protected account/character/economy tables versus imported game-data tables and local overrides; do not assume a fixed list or that protection guarantees a consistent backup. | B5, B9 |
| FFXI-28 | L | D/I | Local SQL/module override preservation | Inventory operator-owned SQL changes and their reproducible application order; identify overwrite risk and module compatibility; verify intended local modifications remain after schema/content update without rewriting upstream gameplay assets. | B4, B5, B6 |
| FFXI-29 | C | I | Database-consistent maintenance | Establish a tested consistency point for backup/import/migration and ensure affected writes are quiesced or protected by validated DB semantics. Verify schema/data postconditions before allowing dependent services to start. | B2, B5, B9 |
| FFXI-30 | C | D/I | Backup inventory and retention | Inventory current database backup scope including full and partial options where offered, configuration, local modules, topology/route mappings, versioned artifacts and recovery dependencies. Enforce retention, private storage and verifiable integrity; partial is never labeled complete. | B3, B4, B5 |
| FFXI-31 | C | I | Isolated restore and recovery drill | Restore to a separate test installation with compatible binaries, DB schema, settings, content and routing; verify authorization, representative character state and expected service readiness/zone transitions before declaring recovery acceptable. | B2, B4, B5 |
| FFXI-32 | C | I/P | Version-aligned rollback feasibility | Identify whether prior binaries/image, schema, relevant persistent data and local customization can be restored together. Record irreversible migrations and any data-loss window; never promise a binary-only rollback or silently overwrite newer character progress. | B2, B5, B9 |
| FFXI-33 | C | I | Migration to new hardware or deployment profile | Export an authorized recovery package excluding transferable secrets by default; configure new target paths, secret identities, architecture and advertised routes, validate local test before cutover and retain a recovery option. | B2, B3, B4 |

## 6. Administration, compatibility and governance

| ID | Class | Basis | Candidate capability | Observable acceptance outcome | Evidence |
|---|---|---|---|---|---|
| FFXI-34 | O | D/I | Local account administration | Inventory supported legitimate create/disable or other account administration actions in selected revision and verify authorized target and result; do not expose password hashes, collect plaintext passwords, or conflate emulator accounts with PSMS/retail accounts. | B2, B9, B10 |
| FFXI-35 | L | D/I | Game Master privileges | Distinguish in-game character privileges and available versioned GM commands from PSMS administration. Apply least privilege, require explicit authorization for game-state mutation, audit results, and never assume direct database manipulation is safe or necessary. | B4 |
| FFXI-36 | O | I/P | Moderation and privacy | Where the version supports moderation, identify the actual allowed actions, affected local account/character and evidence; define retention and review of sensitive records without publishing player state or ban lists. | B4, B5, B9 |
| FFXI-37 | L | D/I | Target client-version coordination | Track approved server revision and expected client version separately, identify when dbtool changes client targeting, and verify compatible client login/zone entry after an update. No promise of all launcher/client combinations or automatic proprietary client downloads. | B5, B9, B10 |
| FFXI-38 | O | D/I | Extension lifecycle and dependency inventory | Record approved user-supplied module identities, source/revision, compatibility and enabled status; require explicit review for executable extensions and distinguish acquisition, build/import, loaded and tested. Do not repackage unlicensed content. | B6 |
| FFXI-39 | L | D/I | Module execution phase distinction | Account for upstream module mechanisms that apply at compilation, runtime script load or SQL import. Evaluate changes and required migration/rebuild/restart independently; disabling a module does not automatically reverse its prior database or gameplay mutations. | B6, B9 |
| FFXI-40 | L | D/I | Collision/navigation data readiness | Record image or other permitted navigation/mesh data source, revision, mounting and readiness where required. Verify intended zone behavior and missing/incompatible-data symptoms rather than assume the base server distribution is sufficient. | B3 |
| FFXI-41 | O | D/I | Game-content compatibility and feature disclosure | Show selected revision's validated gameplay/expansion coverage where actually tested, distinguish unsupported from unknown, and avoid claiming complete retail parity. Direct gameplay defect remediation belongs to the emulator/module maintainer, not generalized PSMS management. | B1, B11 |
| FFXI-42 | C | P | Authorization and operation audit | Record actor, exact deployment target, reviewed intent, impact, authority, action outcome, warnings and recovery evidence. Protect sensitive records; no public default management endpoint, covert state changes or arbitrary remote execution. | B3, B4, B5; owner distribution direction |

## 7. Lifecycle distinctions retained for cross-game comparison

These are discovery observations, not an approved universal state model.

- **Install/build state:** source/image acquired with known provenance, appropriate artifacts available, required dependencies and local data discovered.
- **Database state:** not initialized, initialized, needs migration, undergoing maintenance, compatible/reachable, or uncertain. DB version, protected classes and backup scope are separately observable.
- **Service state:** expected roles discovered from the selected revision, with role-by-role state and dependencies; aggregate readiness does not replace per-service evidence.
- **Zone state:** configured/disabled and assigned to actual map endpoint, then verified reachable by the intended client. Multiple zones may share one map process; independent map process does not necessarily mean independent persistent state.
- **Session state:** local login/access and zone transfer success are different observations; a permitted client test can expose misrouting missed by checking listening ports.
- **Configuration state:** upstream defaults, operator overrides, effective values and persisted route assignments may drift after updates; version-aware reconciliation must distinguish intended customization from surprise replacement.
- **Customization state:** selected module, applicable execution phase, installed/loaded and compatibility-tested; successful runtime removal alone does not prove database mutations have been undone.
- **Recovery state:** authorized, consistent backup of explicit data scope and artifact provenance; isolated restore against compatible versions, service and routing verification; no rollback guarantee where migrations or content changes are irreversible.

Implications worth comparing:
1. **A logical game installation can contain a changing collection of dependent service roles, rather than one dedicated executable.** Do not mandate that every game has the same kinds of roles.
2. **A world, zone, service role and process are distinct concepts.** Do not equate a LandSandBoat zone with an AzerothCore realm or ARK map instance without examining persistence and control boundaries.
3. **The database participates in both gameplay persistence and network configuration.** A database migration can leave all processes running yet make zones unreachable due to changed advertised routing.
4. **Build, schema, data imports, modules and client compatibility may require coordinated updates.** Separate administrative authority, game state mutations and update effects; never presume that restoring old executables alone reverses a data migration.
5. **Upstream documentation changes.** The current quick-start service enumeration and its older count illustrate why a version-specific supported capability inventory matters.

## 8. Publicly distributable, independently self-hosted PSMS

The owner explicitly wants other people to be able to use PSMS from GitHub. Treat the following as cross-game discovery constraints to carry forward (not extra numbered FFXI rows):

- A fresh PSMS installation needs documented supported platforms, prerequisites, version selection, configuration examples and an independently verifiable first-run experience. No reliance on the owner's machines, paths, network, login accounts, secrets or historical deployment.
- Separate PSMS code, documentation and permitted integration assets from game clients, emulator releases, third-party modules and private operator data. Acquire upstream server components through their authorized distribution channels; document provenance and applicable license requirements. Do not package proprietary assets or player databases in PSMS.
- Make user-controlled storage, instance identity, credentials, access policy and endpoint bindings independently configurable and private by default. Include only sanitized example settings and test fixtures in distributable artifacts; ensure logs, backups, credentials and local config do not leak into release packages or issue reports.
- Publish a supported-profile/capability matrix and a version-specific validation status, including explicit unsupported/unknown states. GitHub is a distribution/documentation and collaboration location, not a promise of hosted game servers or service availability.
- PSMS licensing, deployment packaging, release channel, installation method and public contribution/support policies remain open for owner review after capability comparison. Any license and distribution decisions must respect dependencies' applicable obligations.

## 9. Decisions deferred for owner review

- Preferred LandSandBoat profile and host(s), including native builds or upstream images; no choice made.
- Intended one- or multiple-map topology and local/private/public network scope; no exposure authorized.
- Which settings, modules, GM and account-management actions PSMS should expose and what changes require approval.
- Required client compatibility, acceptable module/gameplay coverage, backup retention, restoration objectives and data-loss/downtime policy.
- Whether to expose or leave disabled the optional HTTP interface; no inferred administrative write contract.
- PSMS's public distribution/license/support boundary; independent use is required but a licensing or packaging design is not yet selected.

## 10. Source evidence and limitations

Reviewed 2026-12-16. All sources below are LandSandBoat upstream repository/wiki references, unless identified otherwise. Facts are paraphrased and candidate outcomes are original PSMS requirements proposals. Documentation on a mutable branch/wiki may change; actual implementations must pin the inspected upstream revision and validate corresponding binaries. No runtime test or user deployment was performed.

- **B1:** [LandSandBoat repository and license](https://github.com/LandSandBoat/server) — upstream identity and license metadata.
- **B2:** [Quick Start Guide](https://github.com/LandSandBoat/server/wiki/Quick-Start-Guide) — prerequisites, supported build profiles, database bootstrap, update workflow and enumerated services with multi-map launch. Its service-count prose is inconsistent with its executable list; use the selected revision as authority.
- **B3:** [Maintained upstream container reference](https://github.com/LandSandBoat/server/blob/base/docker/README.md) and [Docker wiki](https://github.com/LandSandBoat/server/wiki/Docker) — published images, platform profiles, separate database and mesh data, settings overrides, optional HTTP API, initialization and composition. No recommendation to copy example network exposures or credentials.
- **B4:** [Post-Install Guide](https://github.com/LandSandBoat/server/wiki/Post-Install-Guide) — configuration precedence, GM administration, zone address assignment, update overwrite risk, backups and connectivity.
- **B5:** [Database Management](https://github.com/LandSandBoat/server/blob/base/docs/wiki/Database-Management.md) — update/import, backup types, restoration, customizable protected tables, version coordination and persistent customization.
- **B6:** [Module Guide](https://github.com/LandSandBoat/server/wiki/Module-Guide) — declared module selection, C++ compilation, Lua runtime handling and SQL imports.
- **B7:** [Upstream development composition](https://github.com/LandSandBoat/server/blob/base/dev.docker-compose.yml) — role names and representative dependencies; development example is not production deployment approval.
- **B8:** [Zone-settings SQL source](https://github.com/LandSandBoat/server/blob/base/sql/zone_settings.sql) — upstream schema for zone identities, addresses, ports and disabled-zone semantics. Verify actual deployment and storage-engine consistency rather than assume transaction support.
- **B9:** [dbtool source](https://github.com/LandSandBoat/server/blob/base/tools/dbtool.py) — documented update/version handling and database operations; implementation must validate exact release and semantics.
- **B10:** [Client Setup Guide (Windows)](https://github.com/LandSandBoat/server/wiki/Client-Setup-Windows) — distinct client configuration and local emulator account workflow; does not authorize bundling clients.
- **B11:** [Upstream FAQ](https://github.com/LandSandBoat/server/wiki/Frequently-Asked-Questions) — completeness reference no longer maintained, requiring feature-level validation rather than coverage claims.
- **Project context:** [PSMS README](../../README.md), [project status](../../PROJECT_STATUS.md), [AzerothCore inventory](AZEROTHCORE-CAPABILITY-INVENTORY.md), [ARK inventory](ARK-CAPABILITY-INVENTORY.md), [KF2 inventory](KILLING-FLOOR-2-CAPABILITY-INVENTORY.md). Existing inventories are retained independently for later comparison. Previous README/status update may lag the new inventories; those files do not certify these discovery results.

**Discovery result:** 42 grouped capability candidates (18 common, 10 optional reusable, 14 LandSandBoat-specific). Four independent game discovery inventories now contain 150 grouped candidates, prior to deduplication or comparative classification. All remain tentative. Next requirements activity: compare across the selected four inventories, preserve meaningful platform distinctions and identify common versus conditional outcomes for owner review before architecture selection.
