# Historical prompt — do not execute

SUPERSEDED / REJECTED AS OPERATIONAL AUTHORITY — retain solely for chronology; copy-only/manual lifecycle superseded earlier delete/start-all proposals.

### Message 17 (raw node `3a484e28-0590-4173-bb2f-b68bd0070f6b`)

UPDATE blAIne REALM CONTROL TO MANAGE THE COMPLETE INTERNAL SERVER STACK, THEN START EVERYTHING.

Do not create a replacement controller. Modify the existing installed internal controller and dashboard in place:

- Controller:
  `[local-home-path]`

- Installed controller symlink:
  `[local-home-path]`

- Dashboard:
  `[local-home-path]`

- Dashboard service:
  `[local-home-path]`

The Samsung development drive is disconnected. Do not reference, mount, search for, or depend on it.

## COMPLETE SERVER INVENTORY

### Shared Authentication

- Shared-auth database
- Shared authserver
- Internal Compose definition:
  `[local-home-path]`

Shared authentication is infrastructure, not a selectable game realm.

### Realm 1 — Vanilla WotLK

- Slug: `vanilla-wotlk`
- Port: `8085`
- Compose:
  `[local-home-path]`

### Realm 2 — Faction Free

- Slug: `faction-free`
- Port: `8086`
- Compose:
  `[local-home-path]`

### Realm 3 — Worgoblin

- Filesystem slug: `wargoblin`
- Display name: `Worgoblin`
- Port: `8087`
- Compose:
  `[local-home-path]`

### Realm 4 — ARAC

- Slug: `arac`
- Port: `8088`
- Compose:
  `[local-home-path]`

### Realm 5 — Ultimate

- Slug: `ultimate`
- Port: `8089`
- Compose:
  `[local-home-path]`

### Realm 6 — CompAInion

- Slug: `compainion`
- Display name: `CompAInion`
- Port: `8090`
- Internal Compose definition:
  `[local-home-path]`

## REQUIRED CLI OPERATIONS

The controller must support:

- `--start all`
- `--stop all`
- `--restart all`
- `--status`
- `--start <realm>`
- `--stop <realm>`
- `--restart <realm>`
- `--logs <realm>`

Accepted individual realm names:

- `vanilla-wotlk`
- `faction-free`
- `wargoblin`
- `arac`
- `ultimate`
- `compainion`

Preserve any currently working aliases and operations.

## START-ALL BEHAVIOR

`--start all` must:

1. Start shared-auth first.
2. Wait until the shared-auth database is healthy.
3. Confirm the authserver remains running.
4. Start all six realms sequentially so startup load is controlled.
5. For each realm:
   - Start its database.
   - Wait for database health.
   - Start its worldserver.
   - Confirm the worldserver remains running.
   - Confirm its expected loopback port is listening.
6. Leave every successfully started realm running.
7. Do not stop previously started realms while continuing through the list.
8. If one realm fails, continue attempting the remaining realms.
9. Return a final concise result showing success or failure for every realm.

Do not launch six databases and worldservers concurrently with one uncontrolled Compose operation. Sequential startup is required, but all successful realms must remain online together when the command completes.

## STOP-ALL BEHAVIOR

`--stop all` must:

1. Stop all six worldservers.
2. Stop their six realm databases.
3. Leave shared-auth running by default.

Preserve a separate explicit operation for stopping shared-auth if one already exists. Do not casually stop shared authentication during ordinary realm testing.

## STATUS DISPLAY

The CLI and dashboard must show:

- Shared-auth database
- Shared authserver
- Vanilla WotLK
- Faction Free
- Worgoblin
- ARAC
- Ultimate
- CompAInion

For each realm, show:

- Realm ID
- Expected port
- Database state and health
- Worldserver state
- Restart count
- Whether the expected port is listening

## DASHBOARD

Update the web dashboard so it visibly includes:

- Shared Authentication
- All six realms
- Start All
- Stop All
- Restart All
- Individual start, stop, restart, status, and logs controls

The dashboard must call the existing internal controller rather than duplicate controller logic.

## SAFETY AND SCOPE

- Internal stable deployment only.
- Do not modify external development data.
- Do not rebuild Docker images.
- Do not run database imports.
- Do not overwrite databases.
- Do not recreate healthy database state.
- Do not change realm IDs or ports.
- Do not create a second authserver.
- Do not add Samsung-drive paths.
- Do not produce a plan and stop.
- Make the changes, validate them, and continue.

## EXECUTION

After updating the controller and dashboard:

1. Run a syntax check on the controller.
2. Reload and restart `blaine-realm-web.service`.
3. Run:
   `[local-home-path] --start all`
4. Run:
   `[local-home-path] --status`
5. Leave all successfully started servers running.

Report only:

- Controller version
- Shared-auth state
- State of all six realms
- Ports listening
- Any failed realm and its concrete failure
- Dashboard service state
- Confirmation that no active internal file references the Samsung drive
