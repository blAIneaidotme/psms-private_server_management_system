# Historical prompt — do not execute

historical requirements evidence, not execution authorization

### Message 4 (raw node `d97db3b3-56cc-46c7-b545-e916437f870d`)

CORRECTION: THIS IS A COPY-BASED DEPLOYMENT, NOT A MOVE.

The external Samsung drive must remain the authoritative working development directory:

`[local-project-path]`

The internal directory must be the independent stable server deployment:

`[local-home-path]`

Copy only the files required to operate the servers from external development storage to internal stable storage.

ABSOLUTE RULES:

- Do not delete, rename, relocate, or modify any source directory on the external Samsung drive.
- Do not use `mv`.
- Do not use `rsync --remove-source-files`.
- Do not remove external files after validation.
- Do not replace external directories with symlinks.
- Do not make the internal stable deployment depend on external-drive paths.
- Preserve the complete external project as the ongoing development workspace.
- Treat internal storage as a separately deployed stable build.
- Existing authoritative internal shared-auth and CompAInion databases must not be overwritten.
- Copy and validate the five remaining realm runtimes one realm at a time.
- After validation, leave both the external development copy and internal stable deployment intact.
- Report any active internal configuration that still references the Samsung drive and correct that reference without deleting the external source.

The intended result is:

EXTERNAL = DEVELOPMENT  
INTERNAL = STABLE DEPLOYMENT  
DEPLOYMENT METHOD = COPY  
SOURCE DELETION = NEVER
