# Killing Floor 2 capability discovery — proposed server management requirements

**Date:** 2026-12-16  
**Status:** Independent discovery draft; no implementation, architecture, hosting topology or integration selected.  
**Scope:** Self-hosted Killing Floor 2 (KF2) dedicated server instances, including stock and optionally modified matches. Killing Floor 1, Killing Floor 3, game-client management beyond connection compatibility, and commercial hosting are out of scope for this pass.

## 1. Discovery method and boundary

Identify the operator outcomes for KF2 without accepting historical Realm Control architecture as the future PSMS design. The goal is to capture the independent management needs of a session-based game before comparing them with AzerothCore and ARK. None of these candidate requirements constitutes a selected architecture or demonstrated working integration.

No user's KF2 server installation, builds, host capacity, live matches, network exposure, client platforms or preferred rules were supplied or inspected. Documented behavior is release/profile-dependent; validate actual settings and administrative interactions on an isolated test instance before implementing an action. No installation or game asset acquisition occurred.

- **C:** provisional game-independent management capability.
- **O:** optional reusable capability, available only where supported and validated.
- **K:** KF2-specific capability, rule or profile distinction; potential abstraction deferred.
- **Basis:** D = documented underlying feature or fact; I = inferred candidate outcome; P = proposed operator policy requiring owner approval.

## 2. Independently observed deployment and operational distinctions

| Dimension | KF2 discovery evidence and implications |
|---|---|
| Distribution | Dedicated tool Steam App 232130; Windows/Linux listed in Steam metadata; anonymous SteamCMD installation described. Validate exact installed build, executable and libraries on target OS. |
| Runtime profiles | Windows launch metadata identifies KFServer.exe. LinuxGSM documents Linux configuration and native-server operational conventions. Actual SteamOS suitability, binary location and startup remain untested; do not infer from the Steam launcher metadata alone. |
| Initialization | Deployment references describe generated configuration on first run. Verify effective path and lifecycle, including platform-specific file names and instance-specific configuration subdirectories. |
| Network | Game and query communication, Steam-related endpoints and optional WebAdmin use separate purposes/protocols. Actual assignments and exposure depend on profile and deployment. |
| Administrative interface | Native WebAdmin is described by deployment references; there is no verified native RCON contract in this discovery. Tripwire publicly announced restrictions on WebAdmin moderation actions in 2020; verify current build and do not restore restricted features by bypass. |
| Session model | A process may host successive maps and matches. Mode, difficulty, length, slots and rotation are session configuration; effective gameplay state can diverge from configured startup rules. |
| Takeover | A secondary operator reference describes idle-server takeover by matchmaking under certain settings. This creates a distinct temporary session authority/intent problem. Validate availability and default against the installed release. |
| Content | Steam Workshop includes maps, mutators and other content. Server installation, map registration, content delivery to intended clients and compatibility are distinct readiness conditions. LinuxGSM warns about Steam Workshop downloads for Epic clients. |
| Recovery scope | Configuration, launch parameters, content references and other proven local operational data are initial recovery targets; no evidence establishes that external account progression or a persistent-world save belongs to the local KF2 server. |

Sources B1–B7. Platform labels describe evidence, not certified host support. No fixed ports, match limits or current progression guarantees are asserted as universal.

## 3. Provisioning, discovery and configuration

| ID | Class | Basis | Candidate capability | Observable acceptance outcome | Evidence |
|---|---|---|---|---|---|
| KF2-01 | C | D/I | Server identity and acquisition | Identify the KF2 dedicated-server distribution separately from the game client; verify App 232130, installed build, acquisition result and selected platform. Anonymous acquisition is a candidate, not an entitlement assumption for client content. | B1, B2 |
| KF2-02 | C | I | Host readiness and resource fit | Check architecture, operating system, required runtime libraries, free storage, CPU/RAM headroom and network reachability. Record measured startup and match loads on the selected host rather than asserting Steam Deck compatibility. | B1, B3 |
| KF2-03 | C | I | Instance inventory and isolation | Create or discover distinct named installations/instances and their launch, configuration, logs and content paths; prove one instance's changes cannot unintentionally overwrite another's settings. | B3, B4 |
| KF2-04 | C | D/I | Endpoint allocation and reachability | Resolve each instance's effective game, query, Steam-related and optional administrative endpoints, protocols and binding scopes; detect collisions and distinguish local connectivity from intended client reachability. | B3 |
| KF2-05 | O | D/I | Distribution and browser visibility | Where supported, show whether the instance appears in the intended discovery service and is reachable by the selected client storefronts; distinguish hidden/private, absent and unknown states. | B1, B3, B4 |
| KF2-06 | K | D/I | First-boot configuration creation | Recognize incomplete initialization; start in an isolated preparation context if approved, wait for configuration generation, stop, identify actual INI paths and preserve defaults before applying settings. A fresh install is not equivalent to an initialized instance. | B2, B3, B5 |
| KF2-07 | C | I | Configuration ownership and integrity | Read desired and effective settings separately; identify platform-specific files and launch overrides, preserve comments/unmanaged values where possible and verify safe persistence after shutdown/start. Never assume a live file edit takes effect. | B3, B5 |
| KF2-08 | C | D/I | Access and credential separation | Keep join credentials separate from administrator credentials and PSMS authorization; avoid printing secrets in logs/history. Confirm password-protected and authorized administration behavior without unnecessarily exposing management endpoints. | B4, B5 |
| KF2-09 | O | P | Reusable instance and session presets | Allow reviewed presets of permitted settings with per-instance override and preview; show which fields differ or require a restart. Do not force a fixed match template on every platform. | B4, B5 |

## 4. Session rules and match lifecycle

| ID | Class | Basis | Candidate capability | Observable acceptance outcome | Evidence |
|---|---|---|---|---|---|
| KF2-10 | K | D/I | Game mode and map identity | Select only maps and modes recognized by the installed build and content set; distinguish stock and custom identifiers. Validate compatible combinations and show the active map/mode, not only launch settings. | B4, B6 |
| KF2-11 | K | D/I | Match rules and capacity | Record configured and effective difficulty, game length, player limit and any supported mode-specific restrictions. Reject or flag invalid combinations and expose unsupported settings instead of silently truncating them. | B4, B5 |
| KF2-12 | K | D/I | Map rotation | Manage ordered rotation and mode-specific map lists where supported; detect unresolved, unavailable or duplicate entries according to policy; verify the actual next-map behavior in a test session. | B4 |
| KF2-13 | K | D/I | Live map and match transition | Treat authorized supported map/mode changes as session-level operations, distinguish them from process restarts, show warning/impact and verify transition outcome or failure. | B4 |
| KF2-14 | K | I | Match lifecycle awareness | Track idle/lobby, active match or wave, intermission and uncertain state when observable; report age of observations and whether match completion can be detected. Never synthesize wave state from process uptime. | B4, B5 |
| KF2-15 | K | D/I/P | Matchmaking takeover policy | Record whether server takeover is configured and whether ownership/session rules can temporarily diverge from operator intent. Surface configured versus observed rules; ask owner whether to permit takeover, and do not automatically reset an occupied session. | B4 |
| KF2-16 | O | D/I | Operator messaging | Where a documented supported messaging facility exists, send and record delivery/uncertainty for maintenance notices and authorized announcements, without storing unnecessary player chat. | B4, B7 |
| KF2-17 | O | I/P | Session-aware maintenance scheduling | Offer maintenance windows and deferral/override rules based on player presence and match boundaries when observable; flag unknown state, require explicit policy for interruption, and show outstanding work. | B4 |

## 5. Operating, maintaining and recovering instances

| ID | Class | Basis | Candidate capability | Observable acceptance outcome | Evidence |
|---|---|---|---|---|---|
| KF2-18 | C | I | Start and readiness | Resolve the correct executable, working directory, arguments and instance identity. Report actual process availability, completion of initialization and game/query readiness separately. | B1, B3, B5 |
| KF2-19 | C | I | Operational health | Differentiate installation present, running, responsive, discoverable, joining successfully when tested, and degraded. A process PID or open network port alone is not proof of a playable match. | B3, B4 |
| KF2-20 | C | I | Graceful stop and restart | Identify supported shutdown and deadline behavior; notify/drain when appropriate, verify process exit and persisted configuration, escalate a forced termination only under approved policy and report disruption. | B3, B5 |
| KF2-21 | C | I/P | Scoped lifecycle operations | Target exact instance(s); display affected hosts and sessions, ensure sibling instances stay unaffected, and show partial failure for any batch action. No implicit game-wide restart. | B3 |
| KF2-22 | O | I/P | Crash detection and recovery policy | Distinguish deliberate stop from unexpected exit; retain diagnostics, bound restart attempts, and prevent automatic recovery loops when configuration, updates or dependencies fail. | B3, B5 |
| KF2-23 | C | I | Logs and operational diagnostics | Locate and retrieve per-instance logs and timestamps; separate initialization, match transitions, downloads, warnings and crashes where available; retain raw evidence and redact secrets. | B4, B5 |
| KF2-24 | C | D/I | Controlled SteamCMD updates and repair | Detect current/candidate build and free-space prerequisites, distinguish normal update from file validation/repair, quiesce per policy, preserve configuration/content references, verify readiness and report any overwrite or failure. | B1, B2, B5 |
| KF2-25 | C | I/P | Release recovery feasibility | Record prior build, config, content and recoverable artifacts; determine whether an authorized prior build can actually be restored before promising rollback. Keep an explicit forward-repair/manual recovery path when older binaries are unavailable. | B1, B2 |
| KF2-26 | C | I | Instance backup and retention | Capture approved recoverable configuration, launch definitions, map cycle, content references and local moderation state as applicable; separate replaceable distribution files, sensitive values and diagnostics. Prove completeness against a versioned inventory. | B3, B4, B5 |
| KF2-27 | C | I | Restore and migration | Restore to an isolated target first; verify correct build/profile, effective rules, map rotation, content load and intended endpoint access. Avoid implying locally owned player progression or persistent-world saves without evidence. | B1, B4 |

## 6. Administration, content and governance

| ID | Class | Basis | Candidate capability | Observable acceptance outcome | Evidence |
|---|---|---|---|---|---|
| KF2-28 | K | D/I | WebAdmin capability and boundary | Recognize KF2's native web administration surface, not an assumed RCON endpoint; discover enablement, configured endpoint, supported authentication and available actions. Use only validated interfaces and keep administration private by default. | B3, B4, B5, B7 |
| KF2-29 | O | D/I | Version-aware administrative actions | Inventory which operations are supported through each legitimate administrative channel on the selected version. Disallowed, removed and unverified actions are explicitly unavailable; never bypass publisher restrictions or assume parity with older guides. | B4, B7 |
| KF2-30 | O | D/I | Player presence and session information | When authorized and available, report player count, slots and limited player identity/session evidence, with freshness and uncertainty. Do not advertise a globally consistent identity model or ingest unrelated client progression data. | B4 |
| KF2-31 | O | D/I/P | Moderation scope and records | Expose only verified permitted moderation actions, preserve relevant local ban/restriction records where supported, require authority and show result. No assumption that historic WebAdmin kick/ban functionality remains enabled. | B7 |
| KF2-32 | O | D/I | Content discovery and acquisition | Record approved Workshop item identity, selected versions/revisions where available, dependencies and download state; distinguish installed, downloading, failed and operationally loaded content; preserve provider provenance. | B4, B6 |
| KF2-33 | K | D/I | Custom map readiness and distribution | Validate recognized custom-map identifiers, server-side registration, rotation and actual client acquisition path; treat storefront differences and missing maps as explicit readiness risks. No unauthorized redistribution. | B3, B4, B6 |
| KF2-34 | O | I | Modification compatibility and controlled changes | Review content compatibility with installed game/mode, client platform and dependencies; detect content updates, allow change previews, test before promotion and record recovery feasibility. No guarantees about third-party content. | B4, B6 |
| KF2-35 | K | D/I | Ranked/progression eligibility awareness | Record any verified server classification or effects of mods and custom settings on progression eligibility; warn about uncertain or changed classification before applying modifications. Do not promise XP, recover external progression or circumvent restrictions. | B4, B6 |
| KF2-36 | C | P | Operation authorization and audit | Identify actor, target, intent, effective action, authorization, result and recovery evidence for administrative or disruptive operations; keep credentials out of audit records. No ownership of public game services or client accounts. | B7; project direction |

## 7. Candidate lifecycle and state distinctions for comparison

These are observations to carry into later cross-game design, not a state-machine schema or approved implementation.

- **Installation/initialization:** files acquired, build known, first-start configuration generated, settings reviewed and verified.
- **Process lifecycle:** intentionally stopped, starting, running, stopping, exited unexpectedly or unknown.
- **Service reachability:** game/query interface responding or degraded, discovery visible or not, optional administration accessible to authorized operator or disabled. Each observation needs independent evidence.
- **Match lifecycle:** idle/lobby, active match, intermission/transition, or unknown. The source and freshness of each observation are explicit. Match completion does not necessarily end the process.
- **Configuration and control:** intended baseline versus effective rules; possible player-initiated temporary takeover versus owner-approved change. Distinguish an allowed temporary difference from unexplained drift.
- **Content readiness:** requested, acquired, registered, compatible with selected clients where tested, and actually loaded; not interchangeable.
- **Maintenance/recovery:** work planned/deferred based on session state; update or restore has independently verified outcomes. Process running alone does not certify success.

Critical implications for PSMS discovery:
1. A game session is not necessarily an installed instance, host, shared database, persistent world or process. Do not make any of those objects compulsory in a future shared abstraction before comparison.
2. Maintenance can be disruptive even where persistent game-world saves are not expected. Determine safe session boundaries and owner interruption policy rather than assuming a universal shutdown sequence.
3. Do not standardize administration by prescribing RCON. A game may instead expose WebAdmin, supported console interactions or no validated remote action at all. Capability absence is useful evidence.
4. A source/config backup is not proof of a working restore or a guarantee of historic build availability; verify recoverability and identify separately managed external player data.
5. Preserve approved custom content identity, entitlement and compatibility constraints. PSMS is a management system, not a game-content redistribution service.

## 8. Questions retained for owner review and later comparison

- Which host and OS profiles, number of instances, client storefronts, rulesets and modes are desired?
- Is matchmaking takeover acceptable? Should private/password-protected and public sessions have different policies?
- Which supported administrative operations are required and what authority boundaries apply?
- Should custom maps/mutators be supported immediately or later? Is progression eligibility important?
- Which events justify interrupting a running match, how long may maintenance wait, and how should unknown match state be handled?
- What local data needs backup and how much downtime is acceptable? What is the acceptable recovery plan if an old distribution build cannot be fetched?

Do not treat these open decisions as authorization to select architecture, host, default passwords, public access, or automation policies.

## 9. Source evidence and limitations

Reviewed 2026-12-16. Facts are paraphrased; acceptance conditions are original PSMS discovery proposals. Tripwire's dedicated-server wiki was inaccessible to retrieval during this pass; secondary operator references are explicitly identified and are not an approved command contract. Primary developer announcement verifies historical restrictions but not the exact current WebAdmin action set. No installation or runtime/moderation/restore experiments performed.

- **B1:** [SteamDB KF2 dedicated server tool metadata](https://steamdb.info/app/232130/) and [launch configuration](https://steamdb.info/app/232130/config/) — third-party mirror of Steam distribution/platform identity and Windows launch entry.
- **B2:** [Deployment operator setup reference](https://2hours.gg/guide/kf2-server-setup) — anonymous SteamCMD acquisition, first-run configuration and update/validation cautions; secondary vendor documentation.
- **B3:** [LinuxGSM KF2 operations documentation](https://docs.linuxgsm.com/game-servers/killing-floor-2) — Linux settings, endpoints, custom configuration subdirectory and Epic storefront Workshop caution; community documentation, not a runtime test.
- **B4:** [KF2 operator administration reference](https://mantascope.com/guides/killing-floor-2-server-admin-guide) — session configuration, rotation, takeover, administration, Workshop registration, compatibility and ranked-state cautions; secondary source. Specific defaults, moderation and progression claims require release-specific corroboration.
- **B5:** [PlaynHost KF2 server setup](https://playnhost.com/knowledgebase/killing-floor-2/how-to-host-a-killing-floor-2-server/) and [first-start operational reference](https://renode.space/blog/killing-floor-2-server-guide) — secondary sources on OS-specific configuration and init/restart behavior. Do not hard-code example file or executable paths.
- **B6:** [KF2 Steam Workshop catalog](https://steamcommunity.com/workshop/browse/?appid=232090) — primary distribution catalog and content types; individual items and player-client compatibility were not tested.
- **B7:** [Tripwire's historical official Steam announcements](https://store.steampowered.com/news/posts/?appids=232090&enddate=1610998007&feed=steam_community_announcements) — developer announcement of WebAdmin restriction changes after abuse; verify installed version rather than assume historical actions remain available.
- **Project context:** [PSMS README](../../README.md), [current project status](../../PROJECT_STATUS.md), [AzerothCore discovery](AZEROTHCORE-CAPABILITY-INVENTORY.md) and [ARK discovery](ARK-CAPABILITY-INVENTORY.md). The existing inventories are for later comparison only; no historical architecture was accepted.

**Discovery result:** 36 grouped capability candidates (16 common, 10 optional reusable, 10 KF2-specific). All classifications remain provisional until additional selected game discovery, comparative review and owner approval. Final Fantasy XI / LandSandBoat is the next owner-selected discovery target, not an implemented integration.
