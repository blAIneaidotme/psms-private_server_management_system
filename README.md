# Private Server Management System

> **Current design direction:** PSMS is a game-independent management hub. Historical blAIne Realm Control is recovered evidence, not the accepted design for either the AzerothCore integration or PSMS. Independent requirements discovery now covers AzerothCore and ARK (separate Survival Evolved and Survival Ascended profiles); Killing Floor 2 and additional selected server types remain to be considered before architecture or a common contract is selected. See the [proposed AzerothCore capability inventory](docs/requirements/AZEROTHCORE-CAPABILITY-INVENTORY.md) and [proposed ARK capability inventory](docs/requirements/ARK-CAPABILITY-INVENTORY.md). The control-plane/adapter/host-agent descriptions and earlier implementation priorities below remain conceptual proposals, not approved architecture.

> **Canonical repository status (2026-12-16):** Realm Control historical recovery is ingested as the AzerothCore management hub, including actual recovered Samsung controller/dashboard and RUN-0006 staging artifacts. Historical variants remain archived, not selected or validated as a deployable release. Generalized implementation and current-runtime reconciliation remain pending.

Private Server Management System is an extensible, self-hosted platform for deploying, configuring, operating, monitoring, updating, and protecting private game servers through a unified management interface.

The project began as a control platform for a local AzerothCore environment containing multiple World of Warcraft realms, supporting services, databases, containers, ports, client configurations, and launch workflows.

As that environment became more capable, it exposed a broader problem: most private servers require the same fundamental operational functions, but each server implements them through different commands, files, runtimes, tools, and administrative interfaces.

Private Server Management System uses the original AzerothCore experience as evidence for discovering requirements of a game-independent management platform, capable of supporting many types of private servers. The historical control platform is not the selected implementation or architecture.

Initial target platforms include:

* AzerothCore and World of Warcraft
* Killing Floor 2
* ARK
* Additional dedicated-server platforms through future adapters

## Mission

The mission of Private Server Management System is to make private server infrastructure easier to understand, operate, maintain, recover, and expand.

The system is intended to provide one place to answer operational questions such as:

* Which servers are installed?
* Which instances are currently running?
* Where is each server located?
* Which ports and resources does each instance use?
* Which services depend on one another?
* Is the server actually healthy?
* When was it last updated?
* Does a valid backup exist?
* What changed?
* Can the server be restored after a failure?

The goal is not merely to launch servers.

The goal is to manage their complete operational lifecycle.

---

## Project Origin

The project originated as an AzerothCore server-management platform.

That environment required centralized control over:

* Multiple World of Warcraft realms
* Shared authentication services
* Realm-specific world servers
* Realm-local character databases
* Docker containers
* Configuration files
* Port assignments
* Server logs
* Client launch profiles
* Server startup and shutdown
* Realm-specific operational states

A local dashboard was created to reduce the complexity of operating these systems manually.

That dashboard established the first working foundation for:

* Starting servers
* Stopping servers
* Viewing logs
* Displaying server state
* Launching associated clients
* Coordinating related services

During development, it became clear that these functions were not unique to AzerothCore.

Killing Floor 2, ARK, Minecraft, Valheim, Project Zomboid, Factorio, and many other private servers require similar operational capabilities even though their technical implementations differ.

The project therefore evolved from a specialized AzerothCore dashboard into a general-purpose private server management system.

AzerothCore remains the first integration and the primary proving environment for the generalized architecture.

**blAIne Realm Control is the PSMS-owned AzerothCore management hub.** See the [recovery archive and ledger](adapters/azerothcore/realm-control/README.md), [RUN-0006 recovery](adapters/azerothcore/realm-control/recovery/RUN-0006-RECOVERY.md), and [PSMS–ExosWoW integration boundary](docs/integrations/PSMS-EXOSWOW-BOUNDARY.md). ExosWoW owns gameplay mechanics, server modules and client addons. PSMS manages lifecycle, configuration, host/infrastructure, deployments, backup and recovery, evidence, and bounded client-launch orchestration. WD5T is the authoritative development location; original Samsung files remain intact and the internal stable deployment is separate.

---

## Core Concept

Private Server Management System separates server management into two primary layers:

1. A generic control plane
2. Server-specific adapters

The control plane provides the management functions that are common across server platforms.

Adapters define how those functions apply to a specific server type.

For example, the same Start operation may:

* Launch a Docker Compose stack for AzerothCore
* Start a native SteamCMD-installed Killing Floor 2 server
* Start an ARK server with a specific map and mod configuration
* Launch a Java process for Minecraft

The user interacts with one consistent management model while each adapter performs the correct server-specific operation.

---

## Core Capabilities

### Server Registration

The system maintains a structured inventory of supported server types and deployed server instances.

A registered instance may include:

* Instance name
* Server type
* Host machine
* Installation path
* Runtime type
* Configuration profile
* Network ports
* Save-data location
* Log location
* Resource limits
* Backup policy
* Update policy
* Current operational state

### Lifecycle Management

The platform is intended to support standardized server lifecycle operations:

* Install
* Configure
* Start
* Stop
* Restart
* Graceful shutdown
* Force termination
* Update
* Back up
* Restore
* Clone
* Migrate
* Remove

Each adapter defines how these operations are executed for its server platform.

### Multi-Instance Management

The system is designed to support multiple instances of the same server type.

Examples include:

* Multiple AzerothCore realms
* Multiple ARK maps
* Separate Killing Floor 2 configurations
* Development and production servers
* Modded and unmodded instances
* Public and private instances

Each instance should maintain independent settings, save data, ports, logs, backups, and lifecycle state unless an adapter explicitly defines shared services.

### Host Management

A host is any machine capable of running managed server instances.

Possible hosts include:

* Steam Deck
* Linux desktop
* Home server
* Mini PC
* Virtual machine
* Dedicated server
* Remote Linux host
* Cloud-hosted system

The platform is intended to track:

* Host identity
* Operating system
* Available CPU
* Available memory
* Disk capacity
* Runtime support
* Installed server instances
* Active processes
* Port usage
* Health state
* Connectivity

The initial implementation may run entirely on one local host while preserving an architecture that can later support multiple machines.

### Configuration Management

The system should support both structured configuration and direct technical access.

Structured controls may expose common settings such as:

* Server name
* Password
* Administrator list
* Player limit
* Difficulty
* Map
* Game mode
* Mod list
* Port assignments
* Restart schedule
* Backup schedule

Advanced users should retain access to the underlying configuration files.

Configuration management should eventually include:

* Validation
* Change history
* Version tracking
* Configuration profiles
* Comparison between revisions
* Rollback
* Pre-change backups

### Monitoring

The platform is intended to monitor both host resources and individual server instances.

Host monitoring may include:

* CPU utilization
* Memory utilization
* Disk usage
* Temperature
* Network activity
* System load
* Available storage

Server monitoring may include:

* Running state
* Process state
* Container state
* Port availability
* Server responsiveness
* Player count
* Uptime
* Crash history
* Update state
* Save activity
* Error conditions

The system should distinguish between a process that merely exists and a server that is actually responsive.

### Logging and Diagnostics

Logs from different server platforms should be accessible through a common interface without removing the original technical detail.

Planned logging capabilities include:

* Live log streaming
* Historical log access
* Search
* Filtering
* Error detection
* Startup diagnostics
* Crash reports
* Update logs
* Backup logs
* Administrative action history
* Health-check results

### Updates

The platform is intended to treat updates as controlled operational procedures.

A complete update workflow may include:

1. Detect an available update.
2. Notify the administrator.
3. Warn connected players.
4. Gracefully stop the server.
5. Create a backup.
6. Apply the update.
7. Validate files and configuration.
8. Restart the server.
9. Confirm server health.
10. Roll back when validation fails.

Adapters may implement updates through:

* SteamCMD
* Git
* Docker images
* Package downloads
* Compiled source
* Custom update tools

### Backup and Recovery

The system is intended to manage persistent server data, including:

* Save files
* Databases
* Configuration files
* Mods
* Plugins
* World data
* Authentication data
* Server-specific assets

Planned backup capabilities include:

* Manual backups
* Scheduled backups
* Pre-update backups
* Pre-configuration-change backups
* Retention policies
* Backup verification
* Restore operations
* Instance cloning
* Migration between hosts

Backup logic must remain server-aware. A simple save-directory copy may be sufficient for one server, while another may require coordinated database and service shutdown procedures.

### Scheduling and Automation

The system is intended to support controlled automation for recurring operations such as:

* Scheduled restarts
* Maintenance windows
* Server updates
* Save backups
* Log cleanup
* Player warnings
* Health checks
* Crash recovery
* Mod synchronization
* Temporary server activation

Scheduled actions should remain visible, reviewable, and auditable.

---

## Adapter Architecture

Each supported server family should be implemented through an adapter.

An adapter defines the operational contract between the generic control plane and a specific server platform.

A server adapter may define:

* Installation procedure
* Supported operating systems
* Supported runtime types
* Required dependencies
* Start command
* Stop procedure
* Graceful shutdown behavior
* Force-stop procedure
* Health checks
* Required ports
* Configuration files
* Save-data locations
* Log locations
* Update procedure
* Backup procedure
* Restore procedure
* Supported settings
* Player-count detection
* Mod-management behavior
* Dependency relationships

Conceptually:

```text
Private Server Management System
├── Control Plane
│   ├── Hosts
│   ├── Server Types
│   ├── Server Instances
│   ├── Lifecycle Operations
│   ├── Monitoring
│   ├── Logs
│   ├── Scheduling
│   ├── Updates
│   ├── Backups
│   └── Audit History
│
├── Host Agent
│   ├── Process Control
│   ├── Container Control
│   ├── File Operations
│   ├── Resource Reporting
│   └── Authorized Command Execution
│
└── Server Adapters
    ├── AzerothCore
    ├── Killing Floor 2
    ├── ARK
    └── Future Platforms
```

The adapter model is intended to prevent the control plane from becoming tightly coupled to any single game or server technology.

---

## Initial Server Integrations

### AzerothCore

AzerothCore is the original platform and first integration.

Its management requirements include:

* Multiple realms
* Shared authentication services
* Realm-specific world servers
* Realm-local character databases
* Docker Compose environments
* Custom modules
* Server configuration files
* Client profiles
* Realm IDs
* Port coordination
* Database backups
* Service dependency management

AzerothCore provides a strong architectural test because it is more complex than a single standalone dedicated-server process.

### Killing Floor 2

Killing Floor 2 is an initial target for validating native SteamCMD-based server management.

Potential integration capabilities include:

* SteamCMD installation
* Server updating
* Map rotation
* Difficulty configuration
* Game-mode configuration
* Workshop content
* Administrator configuration
* Player limits
* Password management
* Web administration settings
* Server health detection

### ARK

ARK is an initial target for examining resource-intensive, modded, persistent-world workloads. The [ARK capability discovery](docs/requirements/ARK-CAPABILITY-INVENTORY.md) separately examines Survival Evolved and Survival Ascended; neither edition nor runtime is selected. Distinct mod sources, save boundaries, cross-map transfer storage, and cluster recovery require edition-aware analysis rather than reuse of AzerothCore realm architecture.

Potential integration capabilities include:

* SteamCMD installation
* Map selection
* Cluster configuration
* Mod management
* Large update handling
* Save backups
* Scheduled restarts
* Player warnings
* Graceful shutdown
* Resource monitoring
* Backup retention
* Recovery validation

---

## Possible Future Integrations

The adapter architecture may later support platforms such as:

* Minecraft Java Edition
* Minecraft Bedrock Edition
* Valheim
* Project Zomboid
* 7 Days to Die
* Palworld
* Terraria
* Factorio
* Satisfactory
* V Rising
* Conan Exiles
* Don’t Starve Together
* Enshrouded
* Rust
* Counter-Strike 2
* Team Fortress 2
* Left 4 Dead 2
* Eco
* Vintage Story
* Quake and Doom source ports

Support for additional platforms should be added deliberately through tested adapters rather than through claims of automatic universal compatibility.

---

## Security Model

Private Server Management System controls executable services, configuration files, persistent data, network ports, and administrative credentials.

It must therefore be designed as an infrastructure administration system.

Security requirements include:

* Authenticated access
* Role-based permissions
* Defined adapter capabilities
* Restricted command execution
* Protected credentials
* Secret management
* Auditable administrative actions
* Configuration history
* Backup before destructive operations
* Explicit confirmation for dangerous actions
* Separation between graceful and forced operations

The web interface should not expose unrestricted shell execution by default.

Adapters should expose bounded and documented operations rather than arbitrary host access.

---

## Design Principles

### Self-Hosted

The platform should remain operable on infrastructure controlled by the user.

### Server-Agnostic Core

The control plane should not contain assumptions that only apply to AzerothCore, SteamCMD, Docker, or a specific game.

### Adapter-Driven Extensibility

New server platforms should be added through defined integration contracts.

### Transparent Operations

The system should show what it is doing, what changed, and whether an operation succeeded.

### Safe State Changes

Updates, configuration changes, restores, and destructive actions should be validated and recoverable.

### Technical Accessibility

Routine operations should be simplified without hiding advanced configuration, logs, or diagnostics.

### Local-First Operation

A network connection may be required to install or update server software, but normal local management should not depend on an external hosted service.

### Evidence-led generalization

Historical AzerothCore functionality informs requirements discovery. Compare the needs of independent server families before selecting abstractions or deciding what to reuse, replace, or reject; preserve the separate stable environment.

---

## Current Project Status

Private Server Management System is currently in cross-game requirements discovery, informed by a specialized historical AzerothCore control platform. Its multi-game architecture remains unselected.

The project is beyond the initial concept stage because a real AzerothCore environment and working control dashboard already exist.

Historical working prototypes demonstrated (not revalidated in this recovery):

* Multi-server lifecycle control
* Local dashboard operation
* Docker-based service management
* Log access
* Client-launch integration
* Multiple related server instances
* Shared and instance-specific service relationships

The generalized platform is still in early development.

The current engineering focus is to separate:

* Generic management functions
* AzerothCore-specific behavior
* Host-level responsibilities
* Instance-level state
* Adapter-defined operations

The project should currently be considered:

* Informed by historically demonstrated AzerothCore prototypes, not independently revalidated in this recovery
* In requirements discovery for broader use; architecture still unselected
* Awaiting approved generalized implementation
* Not yet a complete multi-platform server panel
* Not yet production-ready for untrusted or internet-facing administration

---

## Initial Development Priorities — historical draft

The active stage is requirements discovery across server families, not migration of the legacy architecture. The existing implementation and its prior priority sequence remain historical evidence for comparison. No earlier functionality is automatically accepted as a requirement; no implementation order is approved by this list.

Earlier proposed priorities:

1. Define the host data model.
2. Define the server-type data model.
3. Define the server-instance data model.
4. Define standard lifecycle states.
5. Define the adapter contract.
6. Convert AzerothCore operations into the first adapter.
7. Preserve the existing local dashboard workflow.
8. Add structured health reporting.
9. Add port and path validation.
10. Add backup definitions.
11. Add operation history.
12. Add Killing Floor 2 as the first non-AzerothCore adapter.
13. Add ARK as a more demanding resource and backup test.

---

## Proposed Repository Structure

The final structure has not yet been locked, but the project may evolve toward a layout similar to:

```text
private_server_management_system/
├── apps/
│   ├── control-plane/
│   ├── dashboard/
│   └── host-agent/
│
├── packages/
│   ├── core-models/
│   ├── adapter-sdk/
│   ├── lifecycle-engine/
│   ├── monitoring/
│   ├── backup-engine/
│   └── shared-ui/
│
├── adapters/
│   ├── azerothcore/
│   ├── killing-floor-2/
│   └── ark/
│
├── docs/
│   ├── architecture/
│   ├── adapters/
│   ├── operations/
│   └── security/
│
├── scripts/
├── tests/
└── README.md
```

This structure is directional and may change as the generalized implementation is designed.

---

## Non-Goals

The project is not currently intended to be:

* A commercial hosting marketplace
* A public shared-hosting service
* An unrestricted browser-based shell
* A replacement for every server’s native administration tools
* A claim of immediate compatibility with every private server
* A fully autonomous infrastructure operator
* A system that performs destructive actions without explicit governance

The system should reduce operational complexity while preserving administrator authority and technical visibility.

---

## Long-Term Vision

The long-term objective is to provide one self-hosted interface for managing a diverse private-server environment.

From that interface, an administrator should eventually be able to see:

* Every connected host
* Every installed server platform
* Every deployed instance
* Current runtime state
* Player activity
* Resource utilization
* Port assignments
* Health warnings
* Available updates
* Backup status
* Scheduled operations
* Recent failures
* Administrative history

The system should make routine operation easier without concealing the infrastructure underneath it.

Private Server Management System began as a practical solution for managing AzerothCore.

It is evolving into a modular infrastructure platform for operating private servers of many kinds through one consistent, extensible, and recoverable management system.


---

## Ecosystem role and current direction — 2026-12-22

### PSMS's responsibility

The Private Server Management System (PSMS) is the **private game-server infrastructure and operations project**. Its job is to acquire, build, configure, deploy, launch, monitor, back up, recover, update, and administer private-server environments across supported games.

PSMS owns server processes, runtime/build artifacts, server configuration, databases, backups, realms and instances, host/resource monitoring, ports, lifecycle operations, and infrastructure administration. It does not own AI companion identity, personality, memories, relationships, tactical decisions, or character autonomy.

PSMS is independent of CompAInion Game Substrate (CGS). CGS is the separate AI-character intelligence and gameplay-control project. PSMS should remain fully usable without CGS; CGS should be able to work with supported external game environments without requiring PSMS. If integration is useful, PSMS may eventually expose a narrow, versioned environment descriptor or operational interface (for example, game/realm/instance identity, endpoint, availability, health, and explicitly exposed capabilities). That interface is a design candidate only: no sidecar, event bus, message broker, or mandatory CGS runtime dependency is established or approved here.

Project Continuity Manager (PCM) is a third, independent, out-of-band developer utility. Its sole scope is Codex transcript/session continuity across accounts and sessions. It is not part of PSMS, does not manage servers, and has no runtime integration with PSMS. PCM currently exists as a local Phase 1 prototype and has no established Git repository.

### Current scope and development state

PSMS began with AzerothCore/Realm Control recovery and is being generalized into a multi-game private-server management platform. The legacy Realm Control implementation is valuable historical and operational evidence, but it is not automatically the architecture for the generalized platform. Gameplay modules, addons, companion behavior, and AI character mechanics belong to their respective game/CGS projects rather than PSMS infrastructure management.

Current game/environment work recorded in the wider project includes:

- **FFXI / LandSandBoat:** a local private-server environment has been acquired, built, and operated with database and game services. The environment has supported the FFXI companion-control and Trust research work. This is evidence of a working local FFXI environment, not proof that the generalized PSMS multi-game adapter/control plane is complete.
- **FFXIV / Kawari:** a local modern FFXIV server environment has been acquired and brought through initial local authentication/setup and client connection. This is an experimental server environment, not a production-ready PSMS adapter or complete game service.
- **AzerothCore / WoW:** retained as an important legacy Realm Control recovery target and an intended private-server management target. Historical management prototypes and recovered artifacts are documented; current generalized PSMS runtime status must be verified separately.

The repository's current committed status still records cross-game requirements discovery, historical AzerothCore recovery, and the absence of an approved generalized adapter architecture. Local server acquisition/build/runtime progress should not be confused with completed reusable PSMS product features. Verify current local processes, files, branch, commit, and service health before making operational claims or changes.

### Relationship to CGS

The intended boundary is:

| Concern | Owner | Boundary |
|---|---|---|
| Server installation/build/runtime | PSMS | PSMS owns server artifacts and processes |
| Server configuration/database/backup | PSMS | CGS does not write directly into PSMS stores |
| Realm/instance lifecycle and health | PSMS | CGS may consume a limited status/endpoint descriptor if authorized |
| Companion identity/personality/memory/relationships | CGS | PSMS does not model or persist companion minds |
| Character capabilities/tactics/formation/autonomy | CGS | PSMS does not make gameplay decisions |
| Game action and character outcome | Game/server, observed through CGS adapters | Server-confirmed outcomes remain authoritative |
| Codex transcript/session continuity | PCM | Out-of-band developer tooling only |

Account provisioning and credentials require a later explicit contract. PSMS may own infrastructure account records or secure credential references where those are part of server administration; CGS should receive only the minimum authorized character/session binding it needs. Never place raw infrastructure credentials in companion memories or ordinary profile data. The exact ownership of game-account provisioning versus companion-to-character association remains to be specified per game.

### Current architectural work

The current ecosystem activity is a read-only reconciliation of PSMS, CGS, and PCM using four independent model reviews (Claude, Gemini, Qwen, and Grok). The objective is to compare proposals against actual repositories, local implementation evidence, tests, and operating constraints before approving any redesign.

Proposals such as a generic adapter registry, host sidecar, REST/gRPC service, event bus, environment descriptor, credential vault, and direct server-event integration are research candidates, not current implemented PSMS capabilities. Prefer the smallest interface justified by real CGS requirements. Do not add a message broker or server-side agent merely because a model suggested one.

### Immediate PSMS priorities

1. Preserve the distinction between the working local game-server environments and the still-evolving generalized PSMS architecture.
2. Continue comparative requirements discovery across selected server families and reconcile it with the recovered AzerothCore Realm Control artifacts.
3. Define the minimal PSMS–CGS boundary only after the CGS information needs and PSMS operational model are independently audited.
4. Keep lifecycle, database, backup, and credential operations under PSMS authority; keep gameplay intelligence and companion behavior in CGS.
5. Verify the active repository branch, commit, worktree, and current runtime evidence before implementation or operational changes.

This update clarifies PSMS's role in the three-project ecosystem. It does not approve a final adapter architecture, sidecar, event bus, credential-vault implementation, or CGS integration contract.
