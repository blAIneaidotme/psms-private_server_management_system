# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 19, block 1

Raw node: `5a5b778c-3878-5502-ac4d-5ae6763b5d31`. Local paths withheld where present.

```text
Continue the blAIne Realm Control dashboard work from the active repository:

[local-project-path]

IMPORTANT:
- This is the correct cloned repository.
- [local-project-path] is unavailable.
- Do not search for, request, or depend on the old drive.
- Do not stop because the Git repository currently contains governance/scaffolding rather than the later dashboard implementation.

The dashboard was previously implemented as ops/web/realm_web.py, but that later operational code was never committed to GitHub. Recover the current implementation from the installed Steam Deck deployment.

First, perform read-only discovery:
1. Inspect user systemd services, running processes, installed launchers, and configuration to locate blAIne Realm Control.
2. Inspect [local-home-path] and any related dashboard launcher, Python file, service unit, or installed application files.
3. Use systemctl --user cat/show and resolved executable paths to find the authoritative installed dashboard and controller files.
4. Do not start, stop, restart, or otherwise operate any live server containers during discovery or testing.
5. Do not modify the installed copy until its complete implementation has been recovered into the repository.

Once located:
1. Preserve the installed behavior and import the recovered Realm Control implementation into the active repository under an appropriate tracked structure, retaining ops/web/realm_web.py when consistent with the recovered code.
2. Record exactly where every recovered file came from.
3. Add individual Start, Stop, and Restart controls for:
   - blaine-ac-stable-shared-authserver
   - blaine-ac-stable-shared-auth-database
4. Every displayed realm or shared service must have controls allowing it to be shut down.
5. Preserve existing per-realm controls and Start All / Stop All / Restart All behavior.
6. Use the existing backend/controller architecture. Do not execute arbitrary browser-supplied shell commands.
7. Before stopping or restarting the shared-auth database, require confirmation and safely stop its dependent worldservers and shared authserver first.
8. Starting the shared database individually must not automatically start every realm.
9. Disable controls during operations, prevent duplicate requests, refresh status afterward, and show exact success or failure results.
10. Preserve status handling for exited, starting, healthy/running, stopping, and failed states.

Validate with code-level/unit tests and mocked service operations only. Do not perform live container operations.

Do not modify WoW client launching, Steam shortcuts, client profiles, unrelated AzerothCore configuration, or anything outside the active repository except read-only inspection of the installed deployment.

Do not commit, push, or merge.

At completion report:
- installed implementation paths discovered
- files recovered into the repository
- files changed
- exact shared-service controls added
- dependency behavior
- tests and results
- confirmation that no live services were operated
```
