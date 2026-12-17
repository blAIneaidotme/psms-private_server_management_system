# Asheron's Call / ACEmulator — proposed capability inventory

Date: 2026-12-16. Documentary discovery draft; no architecture or deployment approved.

## Evidence and scope

ACE is a C#/.NET emulator using MySQL or MariaDB. Evaluate Linux, Windows and container profiles separately. The auth, shard and world databases have distinct roles; preserve coordinated recovery boundaries. World base and patch releases are separate from server binaries. Earlier source review identified startup-triggered maintenance flags and a difference between example configuration and class defaults; revalidate exact flags against the chosen release before execution. No installation or runtime test performed.

## Candidate capability groups

C = common candidate; O = optional reusable candidate; A = ACE-specific candidate. All are proposed, not verified implementation. Acceptance conditions below are prospective.

| ID | Type | Desired capability | Acceptance signal |
|---|---|---|---|
| ACE-01 | C | Identify installed build and provenance | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-02 | C | Acquire approved release | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-03 | C | Validate host OS and dependencies | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-04 | C | Track instance paths and configuration | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-05 | C | Protect database credentials | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-06 | C | Validate network endpoints | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-07 | C | Start process without implicit maintenance | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-08 | C | Observe process and readiness separately | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-09 | C | Graceful shutdown | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-10 | C | Explicit forced termination | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-11 | C | Collect logs and diagnostics | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-12 | C | Monitor resource consumption | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-13 | C | Track connected population | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-14 | C | Coordinate backup and restore | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-15 | C | Verify recovery before admission | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-16 | C | Audit administrative operations | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-17 | O | Schedule and cancel shutdown | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-18 | O | Broadcast player warnings | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-19 | O | Control admission independently of process | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-20 | O | Disconnect players under explicit authority | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-21 | O | Manage account creation and roles | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-22 | O | Inspect server statistics | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-23 | O | Manage database-backed settings | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-24 | O | Support native and container deployment profiles | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-25 | O | Track custom content separately | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-26 | A | Identify auth, shard and world databases independently | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-27 | A | Coordinate three-database recovery | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-28 | A | Track world base and patch release compatibility | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-29 | A | Separate schema migration from startup | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-30 | A | Separate automatic world updates from startup | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-31 | A | Separate custom world changes from startup | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-32 | A | Review obsolete-reference cleanup before authorization | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-33 | A | Validate supported client revision and authorized assets | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-34 | A | Preserve ACE command access-level and execution-context restrictions | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-35 | A | Distinguish example configuration from class defaults | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |
| ACE-36 | A | Evaluate AGPL and upstream noncommercial disclaimer separately | Operator can inspect the relevant state or policy and verify the outcome against the selected ACE release; unsupported or unverified behavior is explicit. |

## Operational boundaries

Process existence, world admission, player sessions and database health are separate states. Prior research identified population, world open/close, shutdown scheduling/cancellation, statistics, account creation and broadcast commands; exact syntax, permissions and console versus in-game availability require release-specific verification. Starting a process does not authorize schema migration, world patching, custom content application or cleanup. Require explicit maintenance approval, backup and recovery validation. Track executable, schema, world content and customization versions separately. Never bundle proprietary client assets or credentials.

## Sources and gaps

- https://github.com/ACEmulator/ACE (server, license, configuration and source)
- https://github.com/ACEmulator/ACE/wiki (hosting and administrative documentation)
- https://github.com/ACEmulator/ACE-World-16PY (base world)
- https://github.com/ACEmulator/ACE-World-16PY-Patches (world releases)

This inventory consolidates the prior conversation's documentary findings. Exact source commit, flag names, command syntax, resource recommendations, ports, full setting coverage and acceptance tests remain to be pinned or validated; do not treat this as exhaustive or runtime-certified. Upstream AGPL-3.0 license and educational/noncommercial project disclaimer require separate review. No generalized architecture selected.

Initial inventory: 36 candidate groups (16 C, 9 O, 11 A); expanded below.

## Release-specific verification supplement

Reference profile v1.76.4751 (release commit prefix 7233b0e; not a selected deployment). Source files fetched at the tag:

- [Program.cs](https://github.com/ACEmulator/ACE/blob/v1.76.4751/Source/ACE.Server/Program.cs), blob b8a249c14af31071aad4585bd8b9bfa805585bad. Startup gates include Offline.PurgeDeletedCharacters (with age threshold), PurgeOrphanedBiotas, PruneDeletedCharactersFromFriendLists, PruneDeletedObjectsFromShortcutBars, PruneDeletedCharactersFromSquelchLists, AutoServerUpdateCheck, AutoUpdateWorldDatabase, nested AutoApplyWorldCustomizations, and AutoApplyDatabaseUpdates. World opening depends on database property world_closed. Distinguish read-only update checks from mutation; inspect effective flags and require authorization for each mutation. Acceptance: ordinary start refuses unapproved maintenance; maintenance records exact flags, backup, outcome and recovery evidence.
- [Compose](https://github.com/ACEmulator/ACE/blob/v1.76.4751/docker-compose.yml), blob 384e14e8e93cf1e0097cc1a27973f1dfbeaf0254. Example uses mysql:8.0, database TCP 3306, game UDP 9000–9001, health-gated dependency, persistent db-data, Config, Content, Dats, Logs, Mods mounts, docker.env and open stdin. These are example bindings, not mandatory exposure or approved topology. Pin image digests rather than assuming latest is immutable. Acceptance: enumerate mounts, detect conflicts, preserve secrets, validate actual database readiness independently of mysqladmin ping and game readiness independently of process state.
- [AdminCommands.cs](https://github.com/ACEmulator/ACE/blob/v1.76.4751/Source/ACE.Server/Command/Handlers/AdminCommands.cs), blob 2e6788099e938dcfc7065f8f5ba1cebf349f9436. gamecastlocal requires Developer access, flag None, minimum one argument. Other handlers can require a world session; some are TODO stubs (serverlist, snoop). Do not infer support from a command name or expose gameplay-changing commands as routine infrastructure operations.

Remaining gaps: configuration class/example default comparison not reverified at this tag; complete command registry, database property catalogue, mod lifecycle, resource sizing and exact client compatibility remain unverified. No runtime testing. See final documentary closure below for subsequent review and residual validation gaps.

## Final documentary discovery supplement

Pinned v1.76.4751 sources (paths relative to upstream repository):
- Source/ACE.Server/Config.js.example — af17f8111fd9420fb0ae60158558fc7527d5ef17. Example groups: Server (world name, network, account policy, DAT/mod paths, shutdown, performance monitor, threading, caches, precaching and landblock preload list), MySql (three independently configured endpoints, credentials and sensitive logging), Offline (maintenance), DDD (DAT patching and compressed cache). Network example binds all interfaces, port 9000 plus successor, 128 sessions, 60-second timeout, unlimited per-IP by default; account auto-creation and permission override enabled, work factor 8 and migration enabled. These are example values, not PSMS defaults.
- Source/ACE.Common/OfflineConfiguration.cs — a7d1c970e26c457a9c177b706941732906598ef4. Verified discrepancy: AutoUpdateWorldDatabase, AutoApplyWorldCustomizations, AutoApplyDatabaseUpdates and RecurseWorldCustomizationPaths false in class, true in example. Friend pruning true in both. Ordinary startup therefore requires effective configuration review even with class defaults. Custom SQL ordering is full-path sort; recursive scope and added paths must be reviewed.
- Source/ACE.Server/ACE.Server.csproj — 4a9089059fa695d0c5fdcda647328282f6169fe5. net10.0/x64; older wiki .NET 8 instructions are not the reference release requirement.
- Source/ACE.Server/Managers/PropertyManager.cs — bf8f54713239a6afc2145251087a47b9d3510cf4. Four typed caches; default catalogue and database values; 300000 ms synchronization timer writes changes then reloads database. Manual resync stops timer, performs work and restarts it. Container initialization can change content_folder. Verify effective and persisted values, not command acceptance alone.
- Source/ACE.Server/Command/CommandManager.cs — e2340aeef728d8bf3f5049a52890ea27d180ce31. Reflection registration, mod override/removal, console disable environment variable, console-only and world-required flags, minimum argument validation and in-game access checks. Console is privileged, not equivalent to an ordinary player session. Raw command lines can appear in errors: redact secrets. See [release reference catalogue](ACE-RELEASE-REFERENCE-CATALOGUE.md) for 168 property declarations and 252 command attribute matches across 16 handler files. Static extraction is not a live allowlist.
- Source/ACE.Server/Mods/ModManager.cs — 74a0405757fc3dd86b23b63944ee19b9b0432cfc; ModCommands.cs — 42e8c1012505caa6d8420de7cae5214f7bc524a1; ModMetadata.cs — 4426b9bfe1dca327235fddbf315dc11d30245d01; ModContainer.cs — c64ea07a4c6dc22a5010551e08163c78c7534e6b. Mod subdirectories contain Meta.json and assembly. Metadata includes name, author, description, version, priority, enabled, hot reload, register commands; last three default true. Priority descending; dependency/conflict/version metadata TODO, duplicate check commented out. Developer mod command supports list, enable, disable, toggle, restart, find (global reload), method and settings (Windows explorer). Enable/disable persist metadata. Partial-name first match is unsafe for unattended dispatch. Treat DLLs as executable code; hot reload is not a proven rollback or sandbox. Track installed, configured and active states separately.

Hosting and recovery: upstream wiki recommends 2/4/6/8 threads and 4/8/16/32 GB for 1–10/11–49/50–499/500+ players respectively. Database load and buffer pool compete with server memory. Wiki backup recipe uses transactional dumps for live auth/shard; independent dumps do not establish a shared snapshot. Preserve modified world or reproducible version and customizations; test isolated restore before reopening. Client requires end-of-retail files and matching DATs, direct or optional launcher connection; exact file hashes and supported client revision must be validated at deployment. Do not redistribute proprietary assets. Optional upstream WebAPI and Metrics mods exist, not core guarantees.

References: https://github.com/ACEmulator/ACE/wiki/ACE-Hosting ; https://github.com/ACEmulator/ACE/wiki/Backing-Up-Your-Database ; https://github.com/ACEmulator/ACE/wiki/Manual-Database-Configuration ; https://github.com/ACEmulator/ACE/wiki/ACE-Commands ; https://github.com/ACEmulator/ACE/wiki/Server-Configurable-Options ; https://emulator.ac/how-to-play/ ; https://github.com/ACEmulator/ACE.Mods.WebAPI ; https://github.com/ACEmulator/ACE.Mods.Metrics . Wiki is not release-pinned; source wins where conflicting.

## Additional candidate groups

| ID | Type | Capability | Acceptance signal |
|---|---|---|---|
| ACE-37 | C | Moderation and ban lifecycle | Account ban/unban and list results are audited |
| ACE-38 | C | Credential-safe account operations | Password arguments and logs are redacted |
| ACE-39 | O | Typed live configuration | Boolean, long, double and string values validated separately |
| ACE-40 | O | Configuration persistence reconciliation | Verify cache and database converge after resync or timer |
| ACE-41 | O | Content import and export | Preview exact SQL/JSON payload and verify backup |
| ACE-42 | O | Diagnostic and repair separation | Read-only checks distinguished from optional repairs |
| ACE-43 | O | Optional metrics and API extensions | Detect installed extension and verify its interface before enabling |
| ACE-44 | A | Paired UDP port allocation | Reserve configured port and successor |
| ACE-45 | A | DAT asset compatibility | Verify authorized asset presence and revision |
| ACE-46 | A | DAT patching policy | Explicitly authorize patching and compression cache |
| ACE-47 | A | Harmony mod lifecycle | Track metadata, DLL identity, enabled and actual status |
| ACE-48 | A | Mod command registry changes | Re-enumerate commands after enable, reload or disable |
| ACE-49 | A | Mod priority and ambiguity | Reject ambiguous partial names and unverified dependencies |
| ACE-50 | A | Offline SQL customization ordering | Record recursive scope and sorted full paths |

## Closure and remaining validation

Documentary requirements discovery complete for comparison at grouped capability level: 50 groups (18 C, 14 O, 18 A). No exhaustive per-handler semantic audit, live command enumeration, full class-default comparison beyond Offline, runtime installation, exact client asset hashes, performance benchmark, mod compatibility or restore test. These are explicit later implementation/validation gates, not claims of support. No architecture selected. Next independent discovery: Neverwinter Nights Enhanced Edition.

## Source-evidence supplement — database update ledger false-positive risk (2026-12-17)

A narrowly scoped code review identified a recovery/verification risk relevant to the existing database-update, offline maintenance and recovery capability groups. It does not add a new platform or capability count, select an architecture, or certify a tested defect.

- In [ACE v1.76.4751 Program_DbUpdates.cs](https://github.com/ACEmulator/ACE/blob/v1.76.4751/Source/ACE.Server/Program_DbUpdates.cs#L237-L320) (blob `2ba2212928210e878ce088a26d44ac67aaf88bbd`), previously logged patch filenames are skipped. The SQL-execution attempt catches a MySQL exception and reports failure, but the filename is appended to the applied-update ledger after the catch. The container path also persists the ledger outside the executable distribution. A failed or partially applied patch can consequently appear recorded as applied and be skipped by a later run; actual partial effects depend on the script and database transaction semantics.
- The same sequence is present at [inspected master revision b9bdd523](https://github.com/ACEmulator/ACE/blob/b9bdd523da15f4aeb0259820becb334721c58ab2/Source/ACE.Server/Program_DbUpdates.cs#L240-L319) (blob `634c3f0d2de3442cc07a87d7f9d682964b5526ef`). This is a source observation, not a executed reproduction or a statement about all releases.
- **Management requirement:** Treat the native ledger as an input, not sufficient evidence of success. Preserve it with the corresponding database recovery point. Record script identity and attempted outcome, reconcile any reported error with the expected database version/schema/data postconditions, and classify uncertain or partial changes as unresolved. Do not automatically retry, delete ledger entries, declare success, or reopen the world based only on a recorded filename. Verify behavior with a deliberately failing harmless test migration against disposable test databases in the later implementation phase.

The current platform register and later discovery documents remain unchanged.
