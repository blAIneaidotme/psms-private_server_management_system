# Historical prompt — do not execute

historical requirements evidence, not execution authorization

### Message 7 (raw node `9d982291-8163-4607-9521-5491cba3f6e3`)

CORRECTION — CONTINUE AS COPY-ONLY STABLE DEPLOYMENT.

The prior instruction to remove external source directories was incorrect.

AUTHORITATIVE ARCHITECTURE:

- External Samsung drive:
  `[local-project-path]`
  This remains the complete authoritative DEVELOPMENT workspace.

- Internal storage:
  `[local-home-path]`
  This is the independent STABLE deployed runtime.

ABSOLUTE RULES:

- Do not delete, move, rename, truncate, replace, or modify anything under the external AzerothCore root.
- Do not use `mv` on external source material.
- Do not use `rsync --remove-source-files`.
- Do not use source cleanup commands.
- Do not remove external MySQL, runtime, Compose, repository, client, or development directories.
- Do not replace external directories with symlinks.
- Do not make the internal deployment depend on external paths.
- All deployment transfers are copies from external development storage to internal stable storage.

The previous run was interrupted immediately after the first silent transfer command.

Before continuing, perform only a concise existence check confirming that these external source directories still exist:

- `linux/databases/vanilla-wotlk/mysql`
- `linux/runtime/vanilla-wotlk/etc`
- `linux/runtime/vanilla-wotlk/data`

Do not recursively list or checksum them.

If all three exist, continue the stable deployment using COPY operations only.

If any source directory is missing, stop all migration work and restore that missing external directory from the internal copy where possible. Do not overwrite any external directory that still exists.

Continue copying and validating the five realms one at a time:

1. Vanilla WotLK
2. Faction Free
3. Wargoblin
4. ARAC
5. Ultimate

For every realm:

- Preserve the external development source unchanged.
- Copy required database and runtime state to internal storage.
- Preserve rootless-container ownership and permissions.
- Validate the internal database.
- Validate the internal worldserver.
- Leave the external source intact after successful validation.

Keep shared-auth and CompAInion in their current internal operational state.

At completion:

- External development workspace remains complete.
- Internal stable deployment runs independently.
- No active internal runtime file references the Samsung drive.
- Do not perform any external cleanup.
- Report whether all external source directories remain present.
