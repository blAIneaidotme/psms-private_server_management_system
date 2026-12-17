# Historical prompt — do not execute

historical requirements evidence, not execution authorization

### Message 5 (raw node `33eed85c-34f9-4a61-a990-9d1dec1c3346`)

Proceed with the migration using the completed audit and proposed architecture.

You are authorized to perform Phases 2 through 5 now.

## Confirmed authority rules

Treat these as authoritative and do not replace them with external copies:

- `[local-home-path]`
- `[local-home-path]`
- The currently active internal shared-auth configuration
- The currently working internal CompAInion deployment

Treat the stopped external databases as authoritative only for:

- Vanilla WotLK
- Faction Free
- Worgoblin
- ARAC
- Ultimate

The external CompAInion and external auth data are rollback sources only.

Do not start the external baseline Compose project. It must not run a second authserver or claim ports 3724 or 8085.

## Execution objective

Complete the move of the entire operational AzerothCore environment to:

`[local-home-path]`

The finished environment must operate without the Samsung drive mounted.

This includes:

- Shared authentication
- Vanilla WotLK
- Faction Free
- Worgoblin
- ARAC
- Ultimate
- CompAInion
- blAIne Realm Control
- `blaine-realm-web.service`
- Web dashboard
- Repositories and dirty worktrees
- Build caches required for continued development
- Runtime configuration
- Databases
- Logs and backups
- Shared server assets
- Realm-specific DBC overlays
- Client profiles
- Shared AddOns
- Steam launcher integration
- Profile switching
- Required local Git remotes and symlinks

## Required migration behavior

Perform the work yourself through the terminal.

Do not ask me to paste routine output.

Do not stop merely to report intermediate findings unless:

- destructive deletion is required
- an irreversible database replacement is proposed
- the audit was materially wrong
- there are two genuinely different architectures requiring owner selection

Otherwise, make the safest technically justified choice and continue.

## Migration implementation requirements

### 1. Preserve the current working internal deployment

Before changing anything:

- Create a timestamped migration workspace.
- Record all current symlink targets.
- Back up the current internal Compose files.
- Back up the dashboard unit.
- Back up the Realm Control launcher and symlink.
- Back up Steam `shortcuts.vdf`.
- Create fresh logical dumps of internal shared-auth and CompAInion.
- Record container inspection, mounts, image IDs, restart policies, networks, listeners, and health.
- Save all evidence under:

`[local-home-path]`

Use clear BEGIN and END markers.

### 2. Build stable shared storage

Replace the current release-coupled server-data link with a stable real directory:

`[local-home-path]`

It must contain the verified common:

- `maps`
- `vmaps`
- `mmaps`
- `Cameras`
- base `dbc`

Create realm-specific DBC overlays for:

- Faction Free
- Worgoblin
- ARAC

Ultimate and CompAInion may use the Vanilla-compatible base DBC set unless runtime validation proves otherwise.

Do not duplicate the large common map/vmap/mmap sets unnecessarily.

Use read-only mounts where appropriate.

### 3. Stage the complete internal source and operational trees

Create and populate:

- `[local-home-path]`
- `[local-home-path]`
- `[local-home-path]`
- `[local-home-path]`
- `[local-home-path]`
- `[local-home-path]`
- `[local-home-path]`
- `[local-home-path]`
- `[local-home-path]`
- `[local-home-path]`
- `[local-home-path]`
- `[local-home-path]`

Use `rsync` with preservation and resumability.

Preserve:

- permissions
- timestamps
- symlinks
- executable bits
- hard links where present
- numeric ownership where required
- uncommitted repository changes
- untracked files

Do not substitute clean Git clones for dirty authoritative worktrees.

Generate manifests and verify copies before promotion.

### 4. Create one production shared-auth project

The final production architecture must have exactly one authserver.

Create a dedicated internal shared-auth Compose project containing:

- shared auth database
- one authserver
- the production shared Docker network

Remove the authserver service from the production Vanilla realm definition.

Keep the baseline development project disabled and unable to bind production ports.

All six realm rows must remain present in `realmlist`.

### 5. Create internal realm projects

Create separate internal Compose projects for:

- Vanilla WotLK
- Faction Free
- Worgoblin
- ARAC
- Ultimate
- CompAInion

Each realm must have isolated:

- database state
- runtime configuration
- logs
- worldserver
- module behavior
- DBC overlay where applicable

Each realm must join the shared-auth network.

Use these required realm IDs and host ports:

- Vanilla: ID 1, port 8085
- Faction Free: ID 2, port 8086
- Worgoblin: ID 3, port 8087
- ARAC: ID 4, port 8088
- Ultimate: ID 5, port 8089
- CompAInion: ID 6, port 8090

### 6. Migrate the five stopped external databases safely

Move the physical data for:

- Vanilla
- Faction Free
- Worgoblin
- ARAC
- Ultimate

Perform this from the correct rootless Docker user namespace so numeric ownership remains valid.

Do not copy these MySQL directories as the ordinary desktop UID.

For each database:

- preserve the original external datadir
- copy into a new empty internal destination
- start the database alone
- verify expected schemas
- run appropriate MySQL checks
- produce a logical dump
- record database size and table counts
- stop it cleanly before the next migration stage

Do not overwrite the live internal shared-auth or CompAInion datadirs.

### 7. Build and promote an internal release

Create a new multi-realm release under:

`[local-home-path]`

The release should contain immutable operational definitions and tooling, while mutable data remains in stable `state`, `logs`, `clients`, `shared`, and `backups` paths.

Only update:

`[local-home-path]`

after the staged release passes static verification.

Retain the current CompAInion release as rollback material.

### 8. Validate realms sequentially

Validate in this order:

1. Shared auth
2. CompAInion
3. Vanilla
4. Faction Free
5. Worgoblin
6. ARAC
7. Ultimate

For each realm verify:

- Compose renders
- database becomes healthy
- worldserver remains running
- restart count is stable
- correct realm ID
- correct port
- correct database
- correct shared-auth connection
- correct server-data mount
- correct DBC overlay
- world initialization completes
- no missing maps
- no database import loop
- no permission errors
- no duplicate authserver
- no external Samsung bind mounts

For CompAInion, also verify the already-established command behavior remains functional:

- `.cs`
- duplicate `.cs`
- `.cd`
- duplicate `.cd`
- long-form summon
- long-form dismiss

Do not regress the verified CompAInion module deployment.

### 9. Validate simultaneous operation

After individual validation, run:

- shared auth
- Vanilla
- Faction Free
- Worgoblin
- ARAC
- Ultimate
- CompAInion

Verify listeners:

- 3724
- 8085
- 8086
- 8087
- 8088
- 8089
- 8090

Verify there is only one authserver process.

### 10. Move Realm Control internally

Install the active controller under the internal operational tree.

Update:

`[local-home-path]`

so it resolves only to an internal path.

Update the controller to understand:

- shared auth
- Vanilla
- Faction Free
- Worgoblin
- ARAC
- Ultimate
- CompAInion

It must provide working:

- start
- stop
- restart
- status
- logs
- all-realms operations
- client profile selection
- Steam client launch

Preserve existing concise CompAInion aliases and current launcher behavior.

### 11. Move the dashboard internally

Copy the dashboard source into the internal operational tree.

Update:

`[local-home-path]`

so its `WorkingDirectory`, `ExecStart`, scripts, and dependencies use only internal paths.

Update the dashboard to report the actual internal Compose projects and shared-auth status.

It must recognize CompAInion and no longer report internal shared auth as stopped.

Reload the user daemon and validate the service at:

`127.0.0.1:8765`

### 12. Move client infrastructure internally

Copy the three existing client profiles:

- CompAInion
- Worgoblin
- ARAC

Materialize the shared AddOns directory internally and replace absolute external AddOns links with valid internal links.

Create:

`[local-home-path]`

as a relative symlink to the selected internal profile.

Correct stale saved realm selections where they cause the wrong realm to be chosen.

Do not assume the current external `worgoblin` symlink name represents the selected realm; audit showed it currently resolves to CompAInion.

### 13. Update Steam integration

Stop Steam before modifying `shortcuts.vdf`.

Preserve the existing Steam non-Steam game ID and Proton prefix.

Update the WoW shortcut so it launches the internal active client path.

Keep using Steam/Proton launch integration. Do not replace it with direct Proton execution.

Remove or neutralize the obsolete Samsung drive-letter link in the Proton prefix only after verifying it is not required.

Test launching each relevant client profile through the existing Steam shortcut.

### 14. Remove operational Samsung dependencies

Search all relevant locations for:

`[local-project-path]`

Inspect:

- active Compose output
- container mounts
- environment files
- user systemd units
- Realm Control
- dashboard
- local launchers
- Steam shortcuts
- Proton prefix
- client symlinks
- AddOns links
- internal Git remotes
- build-cache configuration

Historical provenance files and migration records may retain the old path, but no active runtime component may depend on it.

Prove the migration by validating operation with the external path unavailable, without deleting or altering the external copy.

### 15. Startup behavior

Enable only intentional infrastructure startup:

- rootless Docker
- shared auth
- dashboard

Do not automatically start all realm worldservers unless that was already the established operator behavior.

Ensure retired external containers cannot restart automatically.

### 16. Version control

Commit operational source changes in the appropriate internal repository.

Use clear commits for:

- internal path migration
- shared-auth separation
- realm Compose definitions
- controller updates
- dashboard updates
- client/profile migration
- validation tooling

Do not commit secrets, database contents, logs, private client binaries, or private CompAInion material to public repositories.

### 17. Final report

Do not claim completion until all active components have passed validation.

Produce a concise final report containing:

- final internal architecture
- release ID
- authoritative database locations
- realm IDs and ports
- running container names
- service status
- client launcher status
- remaining historical Samsung references
- backup locations
- rollback procedure
- Git commits created
- any item that could not be validated

Begin execution now from the completed audit checkpoint.
