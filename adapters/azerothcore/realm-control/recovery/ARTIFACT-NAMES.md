# Targeted artifact recovery

Search the Samsung drive first; search current WD5T development repositories, home internal stable deployment, and archived backups next. Never write into original or live directories.

| Exact or pattern | Evidence / purpose |
|---|---|
| `blaine-realm-control`, `blaine-realm-control.*` | controller and versioned backups |
| `install-blaine-realm-control.sh`, `blaine-realm-control-v2.sh`, `install-blaine-realm-control-v3.sh` | downloadable historical installers |
| `patch_blaine_realm_control_steam_launch*.sh` | launcher patch revisions |
| `realm_web.py`, `realm_web.py.backup-*` | dashboard and August shared-auth update rollback |
| `clone-vanilla-realm.sh*` | provisioning and historical MySQL preflight fix |
| `blaine-realm-web.service`, `blaine-shared-auth.service` | user services; non-executable archived copies only |
| `blaine-realm-web-open`, `blaine-realm-web.desktop`, `blAIne Realm Control.desktop` | launcher versions |
| `test_realm_controller.py`, `test_realm_web.py` | original tests, not yet recovered |
| `shared-auth-production-validation.log` | historical migration evidence; inspect privately, do not publish raw logs |
| `VAL-0005-created-files.sha256` | historic staging checksum manifest |
| [31 full paths and sizes](RUN-0006-INVENTORY.json) | staging schemas, templates, documentation |

Known local production in November: `/home/deck/Azerothcore/ops/tools/blaine-realm-control` (linked from `~/.local/bin/blaine-realm-control`) and `/home/deck/Azerothcore/ops/web/realm_web.py`. The source repository does not establish current installed state.
