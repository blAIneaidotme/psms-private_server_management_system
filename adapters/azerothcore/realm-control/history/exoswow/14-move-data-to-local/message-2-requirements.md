# Historical prompt — do not execute

SUPERSEDED / REJECTED AS OPERATIONAL AUTHORITY — retain solely for chronology; copy-only/manual lifecycle superseded earlier delete/start-all proposals.

### Message 2 (raw node `5ae18cb0-e7e9-4e4e-b3f4-6883ba64506a`)

EXECUTE THE MIGRATION NOW. DO NOT PRODUCE ANOTHER PLAN, AUDIT, INVENTORY, MIGRATION SCRIPT, OR REQUEST FOR TERMINAL OUTPUT.

SOURCE:
`[local-project-path]`

INTERNAL DESTINATION:
`[local-home-path]`

OBJECTIVE:
Move everything required to operate the AzerothCore servers from the Samsung drive to internal storage. This is a runtime migration, not a repository migration. Complete the operation during this session.

CURRENT AUTHORITY — DO NOT OVERRIDE:

- `[local-home-path]` is the authoritative shared authentication database.
- `[local-home-path]` is the authoritative CompAInion database.
- Internal shared-auth and CompAInion are already functional.
- Do not replace either internal database with external data.
- The Docker images needed by the realms are already in internal rootless Docker storage. Do not copy or rebuild images.
- `[local-home-path]` is already populated and working. Do not rescan, checksum, duplicate, or replace it.

MOVE ONLY THE SERVER-RUNTIME MATERIAL FOR THESE FIVE REALMS:

1. `vanilla-wotlk`
2. `faction-free`
3. `wargoblin`
4. `arac`
5. `ultimate`

For each realm, move:

- Authoritative MySQL state:
  - Source: `[local-project-path]`
  - Destination: `[local-home-path]`

- Worldserver configuration:
  - Source: `[local-project-path]`
  - Destination: `[local-home-path]`

- Realm-specific server data:
  - Source: `[local-project-path]`
  - Destination: `[local-home-path]`

- Runtime Compose definition:
  - Source: `[local-project-path]`
  - Destination: `[local-home-path]`

The filesystem slug is `wargoblin`, even though the realm is called Worgoblin.

DATABASE MOVE REQUIREMENTS:

- Confirm the five external realm database and worldserver containers are stopped.
- Do not stop or replace the internal stable shared-auth or CompAInion services.
- Do not use ordinary host-side copying if it loses rootless-container UID/GID ownership.
- Perform each MySQL transfer from inside the rootless Docker user namespace or through a temporary rootless container.
- Preserve ownership, permissions, timestamps, hidden files, symlinks, and MySQL filesystem structure.
- Use a temporary destination directory.
- Start and health-check the moved database before deleting its external source.
- After database health succeeds, delete the original external MySQL directory so the result is a move, not a permanent duplicate.
- Do not run `db-import`.

COMPOSE CONVERSION REQUIREMENTS:

Convert each copied Compose definition into an internal runtime-only definition:

- Remove all `build`, `context`, `cache_from`, `cache_to`, source-repository, build-cache, and Samsung-drive references.
- Use the existing internal Docker image tags already associated with that realm.
- Bind the database to `[local-home-path]`.
- Bind configuration to `[local-home-path]`.
- Bind realm data to `[local-home-path]`.
- Bind logs to `[local-home-path]` and create a new empty log directory.
- Connect every worldserver to the existing external network `blaine-ac-stable-auth-network`.
- Point `LoginDatabaseInfo` to the internal stable shared-auth database.
- Vanilla must not define or start another authserver.
- Preserve these realm IDs and host ports:
  - Vanilla: realm 1, port 8085
  - Faction Free: realm 2, port 8086
  - Worgoblin: realm 3, port 8087
  - ARAC: realm 4, port 8088
  - Ultimate: realm 5, port 8089
- Do not change CompAInion realm 6 or port 8090.

CONTROL PLANE:

Move only the operational controller and exact dashboard files currently referenced by:

- `[local-home-path]`
- `[local-home-path]`

Place them under `[local-home-path]`.

Replace the external controller symlink with an internal symlink. Update the user service so it contains no Samsung-drive path. Reload the user systemd daemon and restart the web service only after its paths are internal.

DO NOT MOVE:

- WoW clients
- `repositories/`
- Git histories or source trees
- `private/intake/`
- module intake archives
- `linux/builds/`
- build caches
- Docker storage or Docker images
- old logs
- backups
- quarantine
- records
- governance documents
- documentation
- test artifacts
- temporary files
- staging debris

VALIDATION:

Validate one migrated realm at a time:

1. Start its internal database.
2. Confirm MySQL becomes healthy.
3. Start its internal worldserver.
4. Confirm it reaches its normal world-ready state and does not restart-loop.
5. Confirm its expected loopback port is listening.
6. Stop that realm again before validating the next one.

Do not start all five worldservers simultaneously.

After all five validate:

- Leave internal shared-auth and CompAInion in their current operational state.
- Leave the other five migrated realms stopped.
- Confirm the internal controller can address all six realms.
- Search only the active internal Compose, controller, and systemd files for `[local-project-path]`.
- Correct any remaining operational reference.
- Remove empty source directories created by the completed moves, but do not delete excluded material or the external project root.

OUTPUT CONTROL:

- Do not print recursive listings.
- Do not calculate full-tree checksums.
- Do not create another general-purpose migration script.
- Do not ask me to inspect or paste output.
- Do not stop after preparing files.
- Execute the moves.
- Stop only for a concrete command failure that prevents safe continuation.
- At completion, report only:
  - five database destinations
  - five runtime destinations
  - validation result for each realm
  - controller/service internal paths
  - whether any active Samsung-drive dependency remains
  - whether the original moved source directories were removed
