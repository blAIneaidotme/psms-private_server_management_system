# Historical prompt — do not execute

historical requirements evidence, not execution authorization

### Message 4 (raw node `b3923d34-3305-44ca-9f68-735541f5b68d`)

You are working directly on my Steam Deck to repair and complete my AzerothCore storage migration.

## Objective

Move **all AzerothCore servers, databases, runtime assets, control scripts, web dashboard components, client-management infrastructure, and required supporting files** from the external Samsung drive to the Steam Deck’s internal storage so the entire multi-realm environment can operate without depending on the external drive.

The external drive should remain available as the source and rollback copy until the internal deployment is fully verified.

## Important context

The primary external AzerothCore environment has been under:

`[local-project-path]`

The intended internal root is:

`[local-home-path]`

A previous migration attempt copied at least part of the environment internally, but it was incomplete or architecturally incorrect.

Known prior issue:

- A CompAInion release was staged internally.
- Its databases restored successfully.
- Some runtime configuration no longer referenced the Samsung drive.
- Activation failed because Compose expected shared server data at:

  `[local-home-path]`

- The required `maps`, `dbc`, `vmaps`, and `mmaps` assets were located elsewhere inside the release.
- The worldserver restart-looped with:

  `Failed to find map files for starting areas.`

- The failed activation was rolled back.
- Do not assume the current internal state matches that exact stopping point. Inspect it directly.

## Existing AzerothCore architecture

There are multiple realms sharing one authentication service:

1. Vanilla WotLK — realm ID 1 — world port 8085
2. Faction Free — realm ID 2 — world port 8086
3. Worgoblin — realm ID 3 — world port 8087
4. ARAC — realm ID 4 — world port 8088
5. Ultimate — realm ID 5 — world port 8089

There is also a CompAInion development/deployment environment.

Vanilla is the only shared authserver. Derived realms must not start their own authservers.

The environment also includes:

- blAIne Realm Control
- the persistent user service `blaine-realm-web.service`
- realm-specific Compose projects
- databases
- repositories and modules
- server runtime data
- logs and backups
- client-profile switching and launcher support
- shared client addons and realm-specific client modifications

## Your responsibilities

Do not ask me to manually inspect paths or paste command output unless a decision genuinely cannot be made from the machine.

You have terminal access. Perform the inspection yourself.

### Phase 1 — Audit

Inspect both:

`[local-home-path]`

and:

`[local-project-path]`

Determine:

- what was already copied internally
- whether internal files are complete, partial, stale, duplicated, or incorrectly arranged
- all active Compose files and project names
- all bind mounts and absolute paths
- all systemd user services
- all scripts, symlinks, environment files, configuration files, and launcher paths
- all database storage locations and database containers
- all server-data locations containing `dbc`, `maps`, `vmaps`, `mmaps`, and Cameras
- all references to the external Samsung path
- disk-space requirements
- ownership and permissions
- which external directories are authoritative
- whether any internal services are currently active

Do not modify anything until the audit is complete.

### Phase 2 — Design the internal layout

Create a coherent internal architecture under:

`[local-home-path]`

The layout must support all realms and CompAInion without accidental path coupling.

Prefer stable shared locations for assets that are truly common, such as:

`[local-home-path]`

Only share files when they are actually compatible across realms.

Keep realm-specific configuration, modules, databases, logs, and runtime state isolated.

Do not preserve a broken release structure merely because it already exists.

Document the final directory structure before applying it.

### Phase 3 — Safe migration

Perform the migration using a staged, resumable method such as `rsync`.

Requirements:

- preserve permissions, timestamps, symlinks, and executable bits
- do not delete the external source
- do not overwrite newer or authoritative data without validation
- back up internal files before replacing questionable existing copies
- stop only the services necessary for consistency
- ensure database migration is transactionally safe
- avoid running both external and internal instances of the same realm simultaneously
- update absolute paths in Compose files, environment files, scripts, systemd units, launcher configuration, and web-dashboard configuration
- ensure Docker bind mounts reference internal paths
- ensure databases persist internally
- ensure shared authserver architecture remains intact
- ensure only Vanilla starts the authserver

### Phase 4 — Validation

Validate each internal component independently.

For every realm:

- Compose configuration renders successfully
- containers start without restart loops
- correct database is used
- correct realm ID and world port are used
- required server data is mounted and readable
- worldserver reaches a stable running state
- no path under `[local-project-path]` is required
- logs do not show missing maps, database failures, permission errors, or incorrect auth configuration

Also validate:

- blAIne Realm Control
- `blaine-realm-web.service`
- web dashboard access
- per-realm start, stop, restart, status, and logs
- shared client launcher and profile switching
- Steam shortcut integration
- CompAInion summon/dismiss deployment if it is part of the active internal environment

Search the entire internal environment for remaining Samsung-drive references after migration.

### Phase 5 — Cutover

Only after all internal services pass validation:

- set the internal environment as authoritative
- enable the correct systemd user services
- ensure startup behavior is intentional
- leave the external copy untouched as rollback storage
- produce a concise migration report

## Operational rules

- You are responsible for running the commands and interpreting results.
- Do not shift routine inspection work to me.
- Do not request confirmation for low-risk corrective actions that are clearly required.
- Pause only before destructive deletion, irreversible database replacement, or an architectural choice with multiple materially different valid outcomes.
- Do not delete the external environment.
- Do not erase working data.
- Do not claim success until every active realm and control component has been verified from internal storage.
- Use visible BEGIN and END markers in important diagnostic logs.
- Keep a detailed migration log under `[local-home-path]`.
- Commit repository changes where appropriate, with clear commit messages.
- If you find conflicting copies, determine authority using file contents, runtime configuration, database state, timestamps, and active deployment behavior rather than timestamps alone.

Begin by performing the audit yourself. Then present the discovered state, the proposed internal architecture, identified risks, and the exact migration plan before making disruptive changes.
