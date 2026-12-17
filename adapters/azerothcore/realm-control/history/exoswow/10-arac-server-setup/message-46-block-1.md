# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 46, block 1

Raw node: `52edc993-fcd7-4e2c-b5a3-b895b421fc5f`. Local paths withheld where present.

```bash id="realm-control-3-1"
set -Eeuo pipefail

SCRIPT="[local-home-path]"
STAMP="$(date +%Y%m%d-%H%M%S)"
BACKUP="${SCRIPT}.before-client-launch-${STAMP}"

printf '\n== Back up Realm Control ==\n'
cp -a "$SCRIPT" "$BACKUP"
printf 'Backup: %s\n' "$BACKUP"

printf '\n== Install Realm Control 3.1.0 changes ==\n'

python3 - "$SCRIPT" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()

def replace_once(old: str, new: str, label: str) -> None:
    global text
    count = text.count(old)
    if count != 1:
        raise RuntimeError(
            f"{label}: expected exactly one match, found {count}"
        )
    text = text.replace(old, new, 1)

replace_once(
    'VERSION="3.0.0"\n'
    'ROOT="${BLAINE_AZEROTHCORE_ROOT:-[local-project-path]"\n'
    'DOCKER="${BLAINE_DOCKER_BIN:-[local-home-path]"\n'
    '[[ -x "$DOCKER" ]] || DOCKER="docker"\n',
    'VERSION="3.1.0"\n'
    'ROOT="${BLAINE_AZEROTHCORE_ROOT:-[local-project-path]"\n'
    'DOCKER="${BLAINE_DOCKER_BIN:-[local-home-path]"\n'
    '[[ -x "$DOCKER" ]] || DOCKER="docker"\n'
    '\n'
    'STEAM_ROOT="${BLAINE_STEAM_ROOT:-$HOME/.local/share/Steam}"\n'
    'WOW_SHORTCUT_APPID="${BLAINE_WOW_APPID:-[private-shortcut-id]}"\n'
    'PROTON="${BLAINE_PROTON_BIN:-$STEAM_ROOT/steamapps/common/Proton - Experimental/proton}"\n'
    'PROTON_PREFIX="${BLAINE_PROTON_PREFIX:-$STEAM_ROOT/steamapps/compatdata/$WOW_SHORTCUT_APPID}"\n',
    "version and Proton configuration",
)

replace_once(
    'declare -A ROLES=(\n'
    '  [vanilla-wotlk]="canonical Vanilla parent"\n'
    '  [faction-free]="Faction Free"\n'
    '  [wargoblin]="Vanilla placeholder; Wargoblin mod pending"\n'
    '  [arac]="Vanilla placeholder; ARAC mod pending"\n'
    '  [ultimate]="Vanilla placeholder; combined integration pending"\n'
    ')\n',
    'declare -A ROLES=(\n'
    '  [vanilla-wotlk]="canonical Vanilla parent"\n'
    '  [faction-free]="Faction Free"\n'
    '  [wargoblin]="Worgoblin operational"\n'
    '  [arac]="ARAC operational; in-game validation pending"\n'
    '  [ultimate]="Vanilla placeholder; combined integration pending"\n'
    ')\n'
    '\n'
    'declare -A CLIENT_DIRS=(\n'
    '  [wargoblin]="worgoblin"\n'
    '  [arac]="arac"\n'
    ')\n',
    "realm roles and client profiles",
)

replace_once(
    'db_container() { printf \'blaine-ac-%s-database\' "$1"; }\n'
    'world_container() { printf \'blaine-ac-%s-worldserver\' "$1"; }\n',
    'db_container() { printf \'blaine-ac-%s-database\' "$1"; }\n'
    'world_container() { printf \'blaine-ac-%s-worldserver\' "$1"; }\n'
    'client_profile_dir() {\n'
    '  local slug="$1" profile="${CLIENT_DIRS[$slug]:-}"\n'
    '  [[ -n "$profile" ]] || return 1\n'
    '  printf \'%s/private/clients/%s\' "$ROOT" "$profile"\n'
    '}\n',
    "client profile helper",
)

replace_once(
    'wait_healthy() {\n'
    '  local c="$1" timeout="${2:-120}" i s h\n'
    '  for ((i=0; i<timeout; i+=2)); do\n'
    '    s="$(raw_state "$c")"\n'
    '    h="$(raw_health "$c")"\n'
    '    [[ "$s" == "running" && ( "$h" == "healthy" || "$h" == "none" || -z "$h" ) ]] &&\n'
    '      return 0\n'
    '    [[ "$s" == "exited" || "$s" == "dead" ]] && return 1\n'
    '    sleep 2\n'
    '  done\n'
    '  return 1\n'
    '}\n',
    'wait_healthy() {\n'
    '  local c="$1" timeout="${2:-120}" i s h\n'
    '  for ((i=0; i<timeout; i+=2)); do\n'
    '    s="$(raw_state "$c")"\n'
    '    h="$(raw_health "$c")"\n'
    '    [[ "$s" == "running" && ( "$h" == "healthy" || "$h" == "none" || -z "$h" ) ]] &&\n'
    '      return 0\n'
    '    [[ "$s" == "exited" || "$s" == "dead" ]] && return 1\n'
    '    sleep 2\n'
    '  done\n'
    '  return 1\n'
    '}\n'
    '\n'
    'wait_world_ready() {\n'
    '  local c="$1" timeout="${2:-180}" i state\n'
    '  for ((i=0; i<timeout; i+=2)); do\n'
    '    state="$(raw_state "$c")"\n'
    '    [[ "$state" == "exited" || "$state" == "dead" ]] && return 1\n'
    '\n'
    '    if container_running "$c" &&\n'
    '       "$DOCKER" logs --tail 120 "$c" 2>&1 |\n'
    '         grep -Eq \'WORLD: World Initialized|worldserver-daemon\\) ready\'; then\n'
    '      return 0\n'
    '    fi\n'
    '\n'
    '    sleep 2\n'
    '  done\n'
    '  return 1\n'
    '}\n',
    "worldserver readiness check",
)

replace_once(
    'start_runtime() {\n'
    '  local slug="$1" world\n'
    '  world="$(world_container "$slug")"\n'
    '  printf \'Starting %s...\\n\' "${NAMES[$slug]}"\n'
    '  compose "$slug" up -d --no-build worldserver || return 1\n'
    '  wait_running "$world" 120 || {\n'
    '    failure_logs "$world"\n'
    '    fail "${NAMES[$slug]} worldserver did not remain running."\n'
    '    return 1\n'
    '  }\n'
    '}\n',
    'start_runtime() {\n'
    '  local slug="$1" world db\n'
    '  world="$(world_container "$slug")"\n'
    '\n'
    '  if [[ "$slug" != "vanilla-wotlk" ]]; then\n'
    '    db="$(db_container "$slug")"\n'
    '    printf \'Starting %s database...\\n\' "${NAMES[$slug]}"\n'
    '\n'
    '    if container_exists "$db"; then\n'
    '      container_running "$db" ||\n'
    '        "$DOCKER" start "$db" >/dev/null || return 1\n'
    '    else\n'
    '      compose "$slug" up -d --no-build database || return 1\n'
    '    fi\n'
    '\n'
    '    wait_healthy "$db" || {\n'
    '      failure_logs "$db"\n'
    '      fail "${NAMES[$slug]} database did not become healthy."\n'
    '      return 1\n'
    '    }\n'
    '  fi\n'
    '\n'
    '  printf \'Starting %s worldserver...\\n\' "${NAMES[$slug]}"\n'
    '  compose "$slug" up -d --no-build --no-deps worldserver || return 1\n'
    '\n'
    '  wait_running "$world" 120 || {\n'
    '    failure_logs "$world"\n'
    '    fail "${NAMES[$slug]} worldserver did not remain running."\n'
    '    return 1\n'
    '  }\n'
    '\n'
    '  printf \'Waiting for %s world initialization...\\n\' "${NAMES[$slug]}"\n'
    '  wait_world_ready "$world" 180 || {\n'
    '    failure_logs "$world"\n'
    '    fail "${NAMES[$slug]} worldserver did not report ready."\n'
    '    return 1\n'
    '  }\n'
    '}\n',
    "safe realm startup",
)

replace_once(
    'restart_realm() {\n'
    '  stop_realm "$1" || return 1\n'
    '  start_realm "$1"\n'
    '}\n',
    'restart_realm() {\n'
    '  stop_realm "$1" || return 1\n'
    '  start_realm "$1"\n'
    '}\n'
    '\n'
    'launch_client() {\n'
    '  local slug="$1" client_dir client_exe log_dir log_file pid_file\n'
    '\n'
    '  valid_slug "$slug" || {\n'
    '    fail "Unknown realm slug: $slug"\n'
    '    return 1\n'
    '  }\n'
    '\n'
    '  check_static || return 1\n'
    '\n'
    '  if ! client_dir="$(client_profile_dir "$slug")"; then\n'
    '    fail "No dedicated client profile exists yet for ${NAMES[$slug]}."\n'
    '    return 1\n'
    '  fi\n'
    '\n'
    '  client_exe="$client_dir/Wow.exe"\n'
    '  log_dir="$ROOT/linux/runtime/$slug/logs"\n'
    '  log_file="$log_dir/client-launch.log"\n'
    '  pid_file="$ROOT/linux/runtime/$slug/client.pid"\n'
    '\n'
    '  [[ -s "$client_exe" ]] || {\n'
    '    fail "Client executable is missing: $client_exe"\n'
    '    return 1\n'
    '  }\n'
    '\n'
    '  [[ -x "$PROTON" ]] || {\n'
    '    fail "Proton executable is unavailable: $PROTON"\n'
    '    return 1\n'
    '  }\n'
    '\n'
    '  [[ -d "$PROTON_PREFIX" ]] || {\n'
    '    fail "Proton prefix is unavailable: $PROTON_PREFIX"\n'
    '    return 1\n'
    '  }\n'
    '\n'
    '  mkdir -p "$log_dir"\n'
    '\n'
    '  printf \'Launching %s client...\\n\' "${NAMES[$slug]}"\n'
    '  printf \'  Client: %s\\n\' "$client_exe"\n'
    '  printf \'  Proton: %s\\n\' "$PROTON"\n'
    '\n'
    '  (\n'
    '    cd "$client_dir" || exit 1\n'
    '\n'
    '    nohup env \\\n'
    '      STEAM_COMPAT_CLIENT_INSTALL_PATH="$STEAM_ROOT" \\\n'
    '      STEAM_COMPAT_DATA_PATH="$PROTON_PREFIX" \\\n'
    '      STEAM_COMPAT_INSTALL_PATH="$client_dir" \\\n'
    '      STEAM_COMPAT_APP_ID="$WOW_SHORTCUT_APPID" \\\n'
    '      SteamAppId="$WOW_SHORTCUT_APPID" \\\n'
    '      SteamGameId="$WOW_SHORTCUT_APPID" \\\n'
    '      "$PROTON" run "$client_exe" \\\n'
    '      >>"$log_file" 2>&1 &\n'
    '\n'
    '    printf \'%s\\n\' "$!" > "$pid_file"\n'
    '  )\n'
    '\n'
    '  printf \'%s client launch requested.\\n\' "${NAMES[$slug]}"\n'
    '  printf \'Client log: %s\\n\' "$log_file"\n'
    '}\n'
    '\n'
    'start_and_launch() {\n'
    '  local slug="$1"\n'
    '  start_realm "$slug" || return 1\n'
    '  launch_client "$slug"\n'
    '}\n',
    "client launch functions",
)

replace_once(
    "    printf 'blAIne Realm Control\\nFive-realm AzerothCore manager — v%s\\n' \"$VERSION\"\n",
    "    printf 'blAIne Realm Control\\nFive-realm AzerothCore server and client manager — v%s\\n' \"$VERSION\"\n",
    "menu heading",
)

replace_once(
    "    printf '  6) View recent logs\\n'\n"
    "    printf '  7) Refresh status\\n'\n"
    "    printf '  0) Exit\\n'\n",
    "    printf '  6) View recent logs\\n'\n"
    "    printf '  7) Refresh status\\n'\n"
    "    printf '  8) Start one realm and launch its client\\n'\n"
    "    printf '  9) Launch one client only\\n'\n"
    "    printf '  0) Exit\\n'\n",
    "menu client actions",
)

replace_once(
    "        6) interactive_logs; pause ;;\n"
    "        7) ;;\n"
    "        0) exit 0 ;;\n",
    "        6) interactive_logs; pause ;;\n"
    "        7) ;;\n"
    "        8) select_realm && start_and_launch \"$SELECTED_REALM\"; pause ;;\n"
    "        9) select_realm && launch_client \"$SELECTED_REALM\"; pause ;;\n"
    "        0) exit 0 ;;\n",
    "menu dispatch",
)

replace_once(
    '  blaine-realm-control --restart <realm-slug>\n'
    '  blaine-realm-control --logs <realm-slug> [worldserver|database|authserver]\n'
    '  blaine-realm-control --version\n',
    '  blaine-realm-control --restart <realm-slug>\n'
    '  blaine-realm-control --launch <realm-slug>\n'
    '  blaine-realm-control --start-and-launch <realm-slug>\n'
    '  blaine-realm-control --logs <realm-slug> [worldserver|database|authserver]\n'
    '  blaine-realm-control --version\n',
    "command-line usage",
)

replace_once(
    '  --logs)\n'
    '    [[ $# -ge 2 && $# -le 3 ]] || { usage >&2; exit 2; }\n'
    '    show_logs "$2" "${3:-worldserver}"\n'
    '    ;;\n'
    '  --version) printf \'blAIne Realm Control %s\\n\' "$VERSION" ;;\n',
    '  --launch)\n'
    '    [[ $# -eq 2 ]] || { usage >&2; exit 2; }\n'
    '    launch_client "$2"\n'
    '    ;;\n'
    '  --start-and-launch)\n'
    '    [[ $# -eq 2 ]] || { usage >&2; exit 2; }\n'
    '    start_and_launch "$2"\n'
    '    ;;\n'
    '  --logs)\n'
    '    [[ $# -ge 2 && $# -le 3 ]] || { usage >&2; exit 2; }\n'
    '    show_logs "$2" "${3:-worldserver}"\n'
    '    ;;\n'
    '  --version) printf \'blAIne Realm Control %s\\n\' "$VERSION" ;;\n',
    "command-line dispatch",
)

path.write_text(text)
PY

chmod 0755 "$SCRIPT"

printf '\n== Validate edited script ==\n'

if bash -n "$SCRIPT"; then
  echo "Shell syntax: VALID"
else
  echo "ERROR: Shell syntax validation failed."
  cp -a "$BACKUP" "$SCRIPT"
  echo "Original script restored."
  exit 1
fi

printf '\n== Installed version ==\n'
"$SCRIPT" --version

printf '\n== Installed client profiles ==\n'
grep -n -A5 'declare -A CLIENT_DIRS' "$SCRIPT"

printf '\n== Safe startup command ==\n'
grep -n 'no-build --no-deps worldserver' "$SCRIPT"

printf '\n== New menu actions ==\n'
grep -nE \
  'Start one realm and launch|Launch one client only|--start-and-launch|--launch' \
  "$SCRIPT"

printf '\n== REALM CONTROL 3.1.0 INSTALLED ==\n'
printf 'Backup retained at: %s\n' "$BACKUP"
```
