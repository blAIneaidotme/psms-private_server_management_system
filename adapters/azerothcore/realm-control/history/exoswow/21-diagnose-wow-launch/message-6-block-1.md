# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 6, block 1

Raw node: `ee3ffa35-4c84-5f6f-979d-f3945c0196ce`. Local paths withheld where present.

```text
Update the existing blAIne Realm Control dashboard in:

[local-project-path]

Problem:
The “Shared Services” cards display the Shared Authserver and Shared-Auth Database status, but they provide no way to control those services individually. Every displayed server/service must have dashboard controls.

Implement:

1. Add Start, Stop, and Restart controls to:
   - blaine-ac-stable-shared-authserver
   - blaine-ac-stable-shared-auth-database

2. Preserve the existing per-realm controls and Start All / Stop All behavior.

3. Use the existing backend/service-control architecture. Do not create a separate parallel control mechanism or call arbitrary shell commands from the browser.

4. Dependency behavior:
   - The shared authserver may be stopped or restarted independently.
   - Before stopping or restarting the shared-auth database, show a clear confirmation that all realms and authentication depend on it.
   - A confirmed shared-database stop must gracefully stop dependent realm worldservers, realm databases where required by the existing architecture, and the shared authserver before stopping the shared database.
   - Do not leave dependent containers running against a stopped shared database.
   - Starting the shared database individually must not automatically start every realm.
   - Disable buttons while an operation is running and prevent duplicate requests.

5. After every action, refresh dashboard state and display success or exact failure information. Do not report success merely because the request was accepted.

6. Inspect the existing repository and tests before editing. Follow existing UI styling and endpoint conventions.

7. Validate:
   - Start/Stop/Restart for the shared authserver.
   - Start/Stop/Restart for the shared database.
   - Dependency-safe shared-database shutdown.
   - Existing realm and all-service controls remain functional.
   - Dashboard status correctly reflects exited, starting, healthy/running, stopping, and failure states.

Do not modify WoW client launching, Steam shortcuts, client profiles, or unrelated AzerothCore configuration.

At completion, report:
- files changed
- exact behavior added
- tests run and results
- any live operations performed
- commit hash if committed

Do not push or merge unless I explicitly authorize it.
```
