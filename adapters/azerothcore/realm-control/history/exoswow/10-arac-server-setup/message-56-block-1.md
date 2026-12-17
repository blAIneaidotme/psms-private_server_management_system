# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 56, block 1

Raw node: `08f899a1-1406-4bfd-9297-1e0da255fa50`. Local paths withheld where present.

```bash id="realm-control-stage-4"
set -e

SCRIPT="[local-home-path]"

printf '\n== Add client actions to Realm Control menu ==\n'

python3 - "$SCRIPT" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()

text = text.replace('VERSION="3.0.0"', 'VERSION="3.1.0"', 1)

if 'start_and_launch()' not in text:
    anchor = '\nstart_all() {\n'
    addition = '''
start_and_launch() {
  local slug="$1"

  start_realm "$slug" || return 1
  launch_client "$slug"
}

start_all() {
'''

    if text.count(anchor) != 1:
        raise SystemExit("ERROR: start_all anchor not found.")

    text = text.replace(anchor, '\n' + addition, 1)

old_heading = (
    "    printf 'blAIne Realm Control\\n"
    "Five-realm AzerothCore manager — v%s\\n' \"$VERSION\"\n"
)
new_heading = (
    "    printf 'blAIne Realm Control\\n"
    "Five-realm AzerothCore server and client manager — v%s\\n' \"$VERSION\"\n"
)

if old_heading in text:
    text = text.replace(old_heading, new_heading, 1)

if "Start one realm and launch its client" not in text:
    old_menu = '''    printf '  6) View recent logs\\n'
    printf '  7) Refresh status\\n'
    printf '  0) Exit\\n'
'''

    new_menu = '''    printf '  6) View recent logs\\n'
    printf '  7) Refresh status\\n'
    printf '  8) Start one realm and launch its client\\n'
    printf '  9) Launch one client only\\n'
    printf '  0) Exit\\n'
'''

    if text.count(old_menu) != 1:
        raise SystemExit("ERROR: Menu action anchor not found.")

    text = text.replace(old_menu, new_menu, 1)

if '8) select_realm && start_and_launch' not in text:
    old_dispatch = '''      6) interactive_logs; pause ;;
      7) ;;
      0) exit 0 ;;
'''

    new_dispatch = '''      6) interactive_logs; pause ;;
      7) ;;
      8) select_realm && start_and_launch "$SELECTED_REALM"; pause ;;
      9) select_realm && launch_client "$SELECTED_REALM"; pause ;;
      0) exit 0 ;;
'''

    if text.count(old_dispatch) != 1:
        raise SystemExit("ERROR: Menu dispatch anchor not found.")

    text = text.replace(old_dispatch, new_dispatch, 1)

if 'blaine-realm-control --start-and-launch <realm-slug>' not in text:
    old_usage = '''  blaine-realm-control --launch <realm-slug>
  blaine-realm-control --logs <realm-slug> [worldserver|database|authserver]
'''

    new_usage = '''  blaine-realm-control --launch <realm-slug>
  blaine-realm-control --start-and-launch <realm-slug>
  blaine-realm-control --logs <realm-slug> [worldserver|database|authserver]
'''

    if text.count(old_usage) != 1:
        raise SystemExit("ERROR: Usage anchor not found.")

    text = text.replace(old_usage, new_usage, 1)

if '  --start-and-launch)' not in text:
    old_cli = '''  --launch)
    [[ $# -eq 2 ]] || { usage >&2; exit 2; }
    launch_client "$2"
    ;;
'''

    new_cli = '''  --launch)
    [[ $# -eq 2 ]] || { usage >&2; exit 2; }
    launch_client "$2"
    ;;
  --start-and-launch)
    [[ $# -eq 2 ]] || { usage >&2; exit 2; }
    start_and_launch "$2"
    ;;
'''

    if text.count(old_cli) != 1:
        raise SystemExit("ERROR: Launch command anchor not found.")

    text = text.replace(old_cli, new_cli, 1)

path.write_text(text)
PY

chmod 0755 "$SCRIPT"

printf '\n== Validate stage 4 ==\n'

if bash -n "$SCRIPT"; then
  echo "Shell syntax: VALID"
else
  echo "ERROR: Syntax validation failed."
  cp -a "${SCRIPT}.before-client-launch" "$SCRIPT"
  echo "Original version restored."
  exit 1
fi

printf '\n== Installed version ==\n'
"$SCRIPT" --version

printf '\n== Launcher actions installed ==\n'
grep -nE \
  'start_and_launch|Start one realm and launch|Launch one client only|--start-and-launch' \
  "$SCRIPT"

printf '\n== STAGE 4 COMPLETE ==\n'
```
