# PSMS — selected platform discovery register

**Date:** 2026-12-16  
**Status:** Owner-selected scope register; requirements discovery ongoing. No integration, deployment, architecture, test certification, priority order, commercial distribution or game-content redistribution approved.

## Purpose

PSMS is intended to be a game-independent, publicly distributable management platform that users can operate on their own infrastructure. The owner approved all fifteen additional games proposed during discovery—including the four initially identified as further considerations—before proceeding to cross-game comparative analysis. Selection is authorization to discover requirements, not an assertion that a game is currently supported. Existing source history and independently authored inventories are retained unchanged.

## Owner-directed product positioning and simultaneous design

PSMS is a way for operators to host and manage private servers on infrastructure they control. It is not marketed as a way to play a curated list of games, a game client, a game-content collection, a hosted game service, or a product whose identity belongs to any individual title.

- Lead public-facing product descriptions with the private-server hosting and operational management purpose, not invitations to play named games. Game names remain useful in technical discovery records, integration documentation and verified compatibility references, not as the product's headline or promotional promise.
- Each selected game and server distribution is an independent requirements source. Investigate the full practical range of available operator controls, options, configuration choices, service and session models, distribution and version profiles, persistent-state boundaries, administrative interfaces, lifecycle and recovery procedures, customization mechanisms, dependencies, and unsupported or unknown operations. Record available options and their restrictions at the examined release/profile; distinguish known, inferred, unverified and unsupported behavior. Document remaining coverage gaps rather than asserting completeness without evidence.
- Do not design around AzerothCore first and retrofit all other titles, or select any other game as the template for the system. Finish the selected independent discovery passes before selecting the common platform design. Compare all resulting inventories together and consider their complete set of requirements simultaneously. The discovery order does not establish architectural or implementation priority.
- A shared platform must account for common, conditional and game-specific capabilities. Do not reduce the requirements to only the intersection supported by every game, force unsupported options onto a game, or erase exceptional behavior through premature simplification. Preserve the traceable link between common requirements, optional capabilities, platform-specific distinctions and every original capability candidate.
- The comparative analysis must explicitly identify equivalences, conflicts, incompatible lifecycle and state boundaries, safety/authority differences, conditional support, unclassified or unknown features and evidence gaps. A cross-game coverage review against every original inventory is required before any design is proposed; owner review remains necessary before design selection.
- Continue to distinguish supported operational results from game gameplay, proprietary assets, external player accounts and vendor-specific restrictions. The scope is private-server infrastructure management, not a promise of universal game compatibility or gameplay support.

**Design gate:** All twenty owner-selected game-family discovery targets (twenty-one edition profiles when ARK: Survival Evolved and Survival Ascended are counted separately) must be considered in the requirements comparison. No architecture, runtime, adapter contract, configuration/data model, interface layout, distribution implementation or generalized operational policy is approved by selecting research games or documenting their capabilities. Additional targets can be added to this register for discovery and comparison. Dark Age of Camelot is now owner-selected, expanding the design gate to twenty platform-level targets.

## Owner's intended deployment scope

In addition to making PSMS independently usable by other operators, the owner now intends to manage all twenty selected platform-level targets on their own infrastructure. The owner explicitly intends to run only one game-server deployment at a time personally; other operators may choose to run several concurrently. This is an eventual deployment goal, not confirmation of current installations or resource availability. A logical deployment may require multiple cooperating processes or services. Preserve research into multi-deployment concurrency alongside the owner's single-active-deployment scenario: assess aggregate storage and backups, per-deployment and peak/concurrent CPU/RAM loads, network/interface capacity, endpoint allocation and conflicts, shared dependencies and isolation, host availability and maintenance scheduling before proposing a deployment plan. Measure requirements against actual hardware later; other operators' concurrency, host assignment and hosting profiles remain unselected. This private deployment goal does not make the public system dependent on the owner's personal infrastructure.

## Operating-system support and future console-client consideration

The owner requires PSMS to be usable on both **Linux and Windows**. Treat support for both operating systems as a platform requirement, not an assumption that each managed game server has a native binary for both. Discover separately: the operating system from which an operator uses PSMS, the game's actual host OS/runtime, deployment and management dependencies, storage/permission and networking differences, and any supported container, compatibility or virtualized profile. Verify each supported profile on its real target; flag unsupported and unverified combinations rather than silently substituting a runtime. Hosting on different systems and managing them must remain candidate requirements for cross-game comparison; no specific transport, agent, UI or architecture is chosen.

The owner also wants PSMS to **consider private multiplayer services that genuine PlayStation 3 consoles can connect to**, as a future design consideration only. This does not supersede the current multi-game research, change the twenty selected targets, or authorize console modification or any external service operation. Later assess console/client revision, game-specific independently hostable server availability, login/matchmaking/session or LAN requirements, network routing, client discovery, peer-to-peer versus authoritative/dedicated server roles, compatibility with original hardware separately from emulators, licensing and permitted client dependencies. Community-operated revival services are not necessarily independently hostable and must not be presented as PSMS-supported integrations. Initial research leads for later triage include [Project Lighthouse](https://github.com/LBPUnion/ProjectLighthouse) (open-source server project with PS3-specific connection requirements) and [PS Rewired](https://psrewired.com/) (community service; independently hostable code and per-title support not established by this review). No title added or selected, no console or network changes, no implementation priority. Maintain capability/compatibility boundaries and return to the current server-platform sequence.

## Completed documentary discovery

| Platform/profile | Inventory | Candidate groups |
|---|---|---:|
| AzerothCore / World of Warcraft | [AzerothCore](AZEROTHCORE-CAPABILITY-INVENTORY.md) | 34 |
| ARK: Survival Evolved and Survival Ascended | [ARK](ARK-CAPABILITY-INVENTORY.md) | 38 |
| Killing Floor 2 | [KF2](KILLING-FLOOR-2-CAPABILITY-INVENTORY.md) | 36 |
| Final Fantasy XI / LandSandBoat | [FFXI](FFXI-LANDSANDBOAT-CAPABILITY-INVENTORY.md) | 42 |
| EverQuest / EQEmu | [EQEmu](EVERQUEST-EQEMU-CAPABILITY-INVENTORY.md) | 52 |
| Star Wars Galaxies / SWGEmu | [SWGEmu](SWGEMU-CORE3-CAPABILITY-INVENTORY.md) | 48 |
| Ultima Online / ModernUO | [ModernUO](ULTIMA-ONLINE-MODERNUO-CAPABILITY-INVENTORY.md) | 50 |
| Asheron's Call / ACEmulator | [ACE](ASHERONS-CALL-ACE-CAPABILITY-INVENTORY.md) | 50 |
| Neverwinter Nights: Enhanced Edition | [NWN:EE](NEVERWINTER-NIGHTS-EE-CAPABILITY-INVENTORY.md) | 83 |
| **Total prior to cross-game consolidation** | | **433** |

ACE and NWN:EE grouped documentary discovery passes are complete; release-specific validation gaps remain recorded. NWN:EE additionally records isolated official package/help/schema inspection ([91-key native schema and command evidence](NWN-EE-NATIVE-SERVER-EVIDENCE.md)) and pinned [NWNX plugin and script catalogue](NWNX-EE-PLUGIN-CATALOGUE.md) (49 plugin directories, 889 matched declaration names). These are separate evidence counts, not additional capability groups. Completed means the documentary requirements discovery pass was recorded. It does not mean implementation, deployment, compatibility or runtime verification is complete. ARK is one inventory covering two distinct editions; do not read the inventory count as a claim of nineteen identical game products or builds.

## Owner-selected additional discovery targets

Entries remain pending independent requirements discovery unless marked complete in the completed-inventory table above. Reference URLs are starting points already identified during game recommendations; hypotheses in the discovery focus column are questions to investigate, not verified features or selected architecture. The order below preserves the recommendation grouping, not an owner-approved implementation priority.

| ID | Game | Candidate source / server type | Genre/operational focus | Discovery focus — hypothesis to investigate | Starting evidence |
|---|---|---|---|---|---|
| EQ | EverQuest | Community emulator: EQEmu | Classic MMORPG | Login/world/zone dependencies, persistence, client-era compatibility, quest/data customization. | [EQEmu server documentation](https://docs.eqemu.dev/server/installation/) |
| SWG | Star Wars Galaxies | Community emulator: SWGEmu / Core3 | Sandbox MMORPG | World processes, persistent economy/housing, configuration and client-data requirements; evaluate authorized client files separately. | [SWGEmu Core3](https://github.com/swgemu/Core3) |
| UO | Ultima Online | Community emulator: ModernUO | Sandbox MMORPG | Shard configuration, persistence and save consistency, custom server content, .NET runtime and deployment. | [ModernUO](https://github.com/modernuo/ModernUO) |
| AC | Asheron's Call | Community emulator: ACEmulator / ACE | Classic MMORPG | Database/version coordination, world persistence, supported client profile, modular C# deployment. | [ACEmulator](https://github.com/ACEmulator/ACE) |
| NWN | Neverwinter Nights: Enhanced Edition | Official dedicated server | Persistent RPG / custom campaigns | Module selection, player/character vault boundaries, persistent world data, administrator roles and game-build compatibility. | [Beamdog server package announcement](https://forums.beamdog.com/discussion/67157/server-download-packages-and-docker-support) |
| CE | Conan Exiles | Official dedicated server | Survival / sandbox RPG | Persistent worlds, game settings, mods and content versioning, client/host compatibility, safe updates. | [Conan Exiles dedicated server documentation](https://www.conanexiles.com/dedicated-servers/) |
| 7DTD | 7 Days to Die | Official dedicated server | Survival / cooperative zombie defense | World generation, map persistence, mod profiles, player/session state and memory/disk resource constraints. | [Dedicated server system requirements](https://support.7daystodie.com/hc/en-us/articles/48451066199188-System-Requirements-for-Dedicated-Server) |
| VH | Valheim | Official dedicated server | Cooperative survival RPG | World and player persistence boundaries, backend choice, access lists, saves, shutdown and mod support where validated. | [Valheim dedicated server guide](https://www.valheimgame.com/support/a-guide-to-dedicated-servers/) |
| VR | V Rising | Official dedicated server | Action RPG / survival | Version-specific profiles, world rule configuration, progression/persistence, backups and client/platform compatibility. | [Stunlock server instructions](https://github.com/StunlockStudios/vrising-dedicated-server-instructions) |
| EN | Enshrouded | Official dedicated server | Fantasy action RPG / survival | Generated configuration, resource requirements, persistent world restoration and player-access policies. | [Enshrouded dedicated server FAQ](https://enshrouded.zendesk.com/hc/en-us/articles/16056312924957-Dedicated-Server-FAQ) |
| PAL | Palworld | Official dedicated server | Creature collection / survival / automation | Persistent worlds, version-aware supported RCON and REST API surface, settings, backup/restore and cross-platform operation. | [Palworld deployment guide](https://docs.palworldgame.com/getting-started/deploy-dedicated-server/) · [Configuration](https://docs.palworldgame.com/settings-and-operation/configuration/) |
| PZ | Project Zomboid | Dedicated server | Zombie survival simulation | Build and mod compatibility, persistent world/player state, simulation settings, update and graceful save behavior. | [Community dedicated server reference](https://projectzomboid.wiki/multiplayer/dedicated-servers/) (secondary; confirm official source during discovery) |
| L4D2 | Left 4 Dead 2 | Dedicated server distribution | Cooperative session-based shooter | Source-engine session/campaign lifecycle, map rotation, player session state, mods and maintenance windows. | [Dedicated-server Steam application metadata](https://steamdb.info/app/222860/) (third-party mirror; confirm actual supported interfaces) |
| MC | Minecraft: Java Edition | Official dedicated server | Sandbox / modded survival RPG | Java/version and mod-loader profiles, per-world state, permissions and extension governance. Java Edition only at this stage. | [Minecraft Java Edition dedicated server](https://www.minecraft.net/en-us/download/server) |
| SAT | Satisfactory | Dedicated server | Factory automation / exploration | Factory/persistent save state, multiplayer session control, large-world resource requirements, migration and operations interfaces. | [Dedicated servers — Satisfactory Official Wiki](https://satisfactory.wiki.gg/wiki/Dedicated_servers) |
| DAOC | Dark Age of Camelot | Community emulator candidate: Dawn of Light | Classic MMORPG | Investigate independent hosting, client compatibility, realm and persistence boundaries, administration and licensing. | [Dawn of Light](https://github.com/Dawn-of-Light/DOLSharp) (research lead; unverified) |

The original fifteen entries are explicitly selected for requirements discovery. EQ (EverQuest / EQEmu), SWG (Star Wars Galaxies / SWGEmu), UO (Ultima Online / ModernUO), AC (Asheron's Call / ACE) and NWN (Neverwinter Nights: Enhanced Edition) have completed documentary inventories linked above; ten original entries remain pending, plus the newly selected DAOC. This includes Project Zomboid, Left 4 Dead 2, Minecraft Java Edition and Satisfactory, previously listed as additional considerations. No owner play history, ownership, entitlements, client installation or host suitability is assumed.

## Discovery requirements and acceptance boundaries

For each newly selected game, independently study the intended server software and release/edition profiles prior to drawing cross-game abstractions. Capture documentary evidence, operational acceptance conditions, limitations, candidate common/reusable/game-specific classifications, and any relevant uncertainties. Use primary upstream documentation and repository sources where available; verify secondary references and record limitations. Preserve previously discovered capabilities rather than reshaping them to fit a new game.

- Identify whether a publisher provides a dedicated server or a separate community emulator is the candidate implementation. Do not equate emulator availability with permission to distribute a proprietary client, original game assets or third-party content. Any applicable license/entitlement constraints require review before implementation and packaging.
- Document independently configurable users, paths, host requirements, game/build identity, storage, credentials, networking, dependency and administrative boundaries. No dependence on the PSMS author's own machines or accounts.
- Separate installation, process readiness, game/session/world availability, persistent state, administrative interfaces and client/mod compatibility. Capture unknown or unsupported capabilities rather than pretending every platform supports identical operations.
- Assess safe maintenance, updating, backups, tested recovery conditions and privacy. Never imply that a running process proves playable service or an existing backup proves recoverability.
- Do not choose a host, game edition, default deployment topology, server image, adapter contract, data model, runtime or architecture before comparison and owner review.
- Do not package proprietary clients, game assets, credentials, private operator configuration or player data in public releases. Users acquire required game/server components separately through authorized sources. PSMS distribution and licensing remain subject to later design and dependency review.

## Current checkpoint and next activity

- **20 game-family discovery targets (21 edition profiles):** nine completed documentary inventories covering ten edition profiles (ARK separately considers ASE and ASA), and eleven pending game entries including DAOC.
- **433 candidate capability groups** recorded, including 50 ACE and 83 NWN:EE groups.
- The comparative analysis across all selected games is deferred until all pending independent discovery passes are completed and their coverage gaps explicitly documented; no deduplication or architecture selection has been performed.
- Next in existing discovery sequence: Conan Exiles. DAOC is appended without changing the existing sequence. Owner may choose a different order without changing the selected scope.

The register is an additive requirements artifact; earlier README/status statements may lag this scope. It does not replace historical evidence or approve previously proposed architectures.
