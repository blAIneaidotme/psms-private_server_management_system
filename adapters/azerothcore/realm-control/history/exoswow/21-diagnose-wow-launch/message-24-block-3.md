# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 24, block 3

Raw node: `2e6f07c8-54d2-5bff-a820-72ba91f35283`. Local paths withheld where present.

```text
Continue in:

[local-project-path]

The tested shared-service controls already exist in this working tree. Deploy them to the running dashboard NOW.

Do not repeat discovery, redesign the controls, commit, push, merge, or operate any server containers.

1. Back up the currently installed files with timestamps:
   - [local-home-path]
   - [local-home-path]

2. Deploy these tested repository files:
   - ops/web/realm_web.py
     to [local-home-path]
   - ops/tools/blaine-realm-control
     to [local-home-path]

3. Preserve ownership and executable permissions.

4. Run syntax validation on the deployed files.

5. Restart ONLY:
   systemctl --user restart blaine-realm-web.service

6. Verify:
   - blaine-realm-web.service is active
   - http://127.0.0.1:8765 loads
   - Shared Authserver has Start, Stop, and Restart buttons
   - Shared-Auth Database has Start, Stop, and Restart buttons
   - shared-database Stop and Restart require confirmation
   - existing realm controls still render

7. Do not start, stop, or restart any realm, database, authserver, or Docker container during deployment validation.

Report the backup paths, deployed hashes, dashboard restart result, and passive UI verification. Stop only on an actual deployment or validation failure.
```
