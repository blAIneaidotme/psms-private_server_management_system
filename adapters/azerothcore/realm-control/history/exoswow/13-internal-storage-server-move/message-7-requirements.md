# Historical prompt — do not execute

historical requirements evidence, not execution authorization

### Message 7 (raw node `8cc57518-fe9b-4c1b-a688-6942b04e6c77`)

Recover the AzerothCore migration after the previous Codex/Konsole session crashed from excessive memory usage.

## Critical operating constraint

The previous session produced excessive terminal output and likely exhausted Konsole memory.

From this point forward:

- Never print recursive inventories, full Compose output, complete container inspections, large file lists, checksums, logs, or search results to the terminal.
- Redirect detailed output to files.
- Show only concise summaries of no more than approximately 30 terminal lines at a time.
- Do not use commands that accumulate the complete output in shell variables.
- Do not use unrestricted recursive `find`, `rg`, `docker inspect`, `journalctl`, or checksum output in the terminal.
- Use `--quiet`, `--count`, targeted paths, bounded results, and output files.
- Process one migration phase at a time.
- Maintain a resumable state file so a terminal crash does not lose progress.
- Do not rerun the completed full audit.

## Existing audit conclusions

Use these findings as the working baseline:

- Internal shared authentication is already active and authoritative.
- Internal CompAInion is already active and authoritative.
- Vanilla, Faction Free, Worgoblin, ARAC, and Ultimate remain authoritative on the external Samsung drive.
- The external drive must remain untouched as rollback storage.
- Internal root:

  `[local-home-path]`

- External source:

  `[local-project-path]`

- Internal shared-auth database:

  `[local-home-path]`

- Internal CompAInion database:

  `[local-home-path]`

- Do not overwrite either internal database with an external copy.
- Do not start the baseline Compose project.
- There must be exactly one production authserver.
- The large common map, vmap, mmap, and Cameras data can be shared.
- Faction Free, Worgoblin, and ARAC require realm-specific DBC handling.
- The dashboard, Realm Control, clients, AddOns links, Steam shortcut, repositories, and the other five realms still require migration.

## Recovery initialization

First, inspect only enough state to determine whether the previous session made any changes after the audit checkpoint.

Do not perform another broad audit.

Create:

`[local-home-path]`

Use:

- `state.env` for the current phase and completion flags
- `actions.log` for concise action records
- `details/` for large command output
- `backups/` for configuration backups
- `manifests/` for copy verification

Determine whether an existing migration-state directory or partially staged multi-realm release already exists.

Record findings in files and print only this summary:

- current active release target
- running internal services
- any newly created staging or release directory
- current migration phase, if recoverable
- whether it is safe to resume

## Execution model

Complete only one bounded phase per Codex run.

At the end of each phase:

1. Write the completion result to `state.env`.
2. Record commands and results in `actions.log`.
3. Print a summary of no more than 20 lines.
4. Stop cleanly.
5. Provide the exact short continuation prompt for the next Codex session.

Do not attempt the entire migration in one session.

## Phase order

Use this sequence:

1. Recovery and checkpoint initialization
2. Configuration and database safety backups
3. Stable shared server-data layout
4. Source repositories and operational files
5. Vanilla database and deployment
6. Faction Free database and deployment
7. Worgoblin database and deployment
8. ARAC database and deployment
9. Ultimate database and deployment
10. Realm Control and dashboard
11. Client profiles, AddOns, and Steam launcher
12. Full simultaneous validation
13. External-drive independence test
14. Final promotion and report

## Current task

Perform **Phase 1 only: Recovery and checkpoint initialization**.

Do not copy the 122 GB tree.

Do not migrate databases.

Do not stop working services.

Do not change Compose files, systemd units, Steam configuration, symlinks, or launcher paths.

Do not calculate full-tree checksums.

Establish the resumable migration state, determine whether the crashed session changed anything after the completed audit, write detailed evidence to files, print the bounded summary, and stop.
