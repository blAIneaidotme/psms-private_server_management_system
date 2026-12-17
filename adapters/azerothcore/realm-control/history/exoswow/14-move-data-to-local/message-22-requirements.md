# Historical prompt — do not execute

historical requirements evidence, not execution authorization

### Message 22 (raw node `43298910-114c-47f1-84df-c59cfa265dec`)

UPDATE THE EXISTING blAIne REALM CONTROL WEB DASHBOARD FOR MANUAL SERVER CONTROL.

Do not start, stop, restart, or test any servers as part of this task.

Modify only the installed internal dashboard and any controller integration required for its buttons to work:

- Dashboard:
  `[local-home-path]`

- Controller:
  `[local-home-path]`

- Service:
  `[local-home-path]`

The dashboard must show these components:

## Shared Infrastructure

- Shared-auth database
- Shared authserver

Provide controls for:

- Start Shared Auth
- Stop Shared Auth
- Restart Shared Auth
- View authserver logs
- View shared-auth database logs

## Realm 1 — Vanilla WotLK

- Slug: `vanilla-wotlk`
- Port: `8085`

## Realm 2 — Faction Free

- Slug: `faction-free`
- Port: `8086`

## Realm 3 — Worgoblin

- Filesystem slug: `wargoblin`
- Display name: `Worgoblin`
- Port: `8087`

## Realm 4 — ARAC

- Slug: `arac`
- Port: `8088`

## Realm 5 — Ultimate

- Slug: `ultimate`
- Port: `8089`

## Realm 6 — CompAInion

- Slug: `compainion`
- Display name: `CompAInion`
- Port: `8090`

Each realm card must have independent buttons for:

- Start
- Stop
- Restart
- Worldserver logs
- Database logs
- Launch client, where an existing launch action is configured

Each realm card must show:

- Realm name
- Realm ID
- Expected port
- Database state
- Database health
- Worldserver state
- Worldserver restart count
- Whether the expected port is listening

## GLOBAL CONTROLS

The dashboard may retain:

- Start All
- Stop All
- Restart All

But these global controls must require a confirmation dialog before executing.

Do not automatically execute any global action when the dashboard opens.

## STATUS REFRESH

- Refresh status automatically at a reasonable interval no faster than once every 10 seconds.
- Do not launch overlapping status requests.
- If a status request is still running, skip that refresh cycle.
- Do not repeatedly start subprocesses faster than the polling interval.
- Do not retain unlimited command output, logs, status history, DOM entries, timers, or subprocess objects.
- Keep only the latest status response and latest action result in memory.
- Log viewers must request a bounded number of recent lines, such as 100–200 lines.
- Do not continuously stream or accumulate logs in the browser.
- Stop dashboard polling when the browser tab is hidden, and resume when visible.
- Ensure only one polling timer exists.

## RESOURCE SAFETY

The previous full-stack test caused the Steam Deck to become progressively slower and freeze.

Do not assume the servers themselves are the cause.

Audit the dashboard code specifically for:

- Duplicate polling timers
- Overlapping HTTP requests
- Unbounded status history
- Unbounded log accumulation
- Repeated Docker subprocesses
- Orphaned subprocesses
- Repeated event-handler registration
- DOM elements appended without replacement
- Memory retained after dialogs or log views close

Correct any such issue found.

Do not add continuous Docker stats polling.

Do not calculate recursive disk usage.

Do not execute `docker stats` continuously.

## EXECUTION LIMITS

- Do not start any realm.
- Do not stop any realm.
- Do not restart any realm.
- Do not run Start All.
- Do not conduct a server load test.
- Do not modify databases.
- Do not modify Compose files.
- Do not rebuild images.
- Do not reference the disconnected Samsung drive.
- Do not replace the dashboard with a new project.
- Preserve all existing working client-launch functions and command aliases.

After editing:

1. Validate Python syntax.
2. Validate controller syntax only if it was modified.
3. Reload the user systemd daemon.
4. Restart only `blaine-realm-web.service`.
5. Confirm the dashboard responds at:
   `http://127.0.0.1:8765`
6. Confirm the status API lists shared authentication and all six realms.
7. Do not operate any server controls.

Report only:

- Dashboard service state
- All displayed servers
- Available controls
- Polling interval
- Memory/resource defects found and corrected
- Confirmation that no realm was started, stopped, or restarted
