# Historical prompt — do not execute

historical requirements evidence, not execution authorization

### Message 6 (raw node `d8324212-e76b-4d53-9224-460de742acbf`)

EMERGENCY CORRECTION — STOP THE CURRENT MIGRATION.

Do not delete, move, rename, truncate, or modify anything under:

`[local-project-path]`

The external Samsung directory is the authoritative development workspace and must remain intact.

Any files already copied to `[local-home-path]` may remain. Treat them as a partial stable deployment.

Immediately cancel all pending source cleanup, `mv`, `rm`, `rsync --remove-source-files`, source-directory removal, or symlink replacement operations.

From this point forward:

- External Samsung drive = development workspace
- Internal storage = stable deployed runtime
- Deployment method = copy only
- External source deletion = prohibited
- Internal runtime dependencies on the external drive = prohibited

Do not restart the migration yet. First determine whether any external source files were already deleted or moved, using concise checks only. Restore anything removed from the external development workspace using the internal copy where possible. Do not overwrite newer external development files.
