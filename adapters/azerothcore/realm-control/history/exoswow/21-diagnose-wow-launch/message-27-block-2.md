# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 27, block 2

Raw node: `94e64cfa-2947-5cc7-8b63-9629de7e2ab8`. Local paths withheld where present.

```text
Deploy the already-tested Realm Control changes from:

[local-project-path]

into the stable playable production copy:

[local-home-path]

Back up and replace:

ops/web/realm_web.py
ops/tools/blaine-realm-control

Preserve ownership and permissions, validate syntax, and restart ONLY:

blaine-realm-web.service

Do not operate any realm or shared-auth containers. Verify that http://127.0.0.1:8765 now displays Start, Stop, and Restart buttons for both shared services.

Do not redirect production paths to the WD drive. Do not commit, push, or merge during deployment.
```
