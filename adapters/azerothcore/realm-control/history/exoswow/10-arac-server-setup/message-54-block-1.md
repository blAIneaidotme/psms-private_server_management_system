# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 54, block 1

Raw node: `d342d712-9c16-47b4-869a-1ef58c79156a`. Local paths withheld where present.

```bash id="realm-control-stage-3"
set -e

SCRIPT="[local-home-path]"

printf '\n== Add client profile helper and launch command ==\n'

python3 - "$SCRIPT" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()

if 'client_profile_dir()' not in text:
    anchor = '''db_container() { printf 'blaine-ac-%s-database' "$1"; }
world_container() { printf 'blaine-ac-%s-worldserver' "$1"; }
'''

    replacement = '''db_container() { printf 'blaine-ac-%s-database' "$1"; }
world_container() { printf 'blaine-ac-%s-worldserver' "$1"; }

client_profile_dir() {
  local slug="$1" profile="${CLIENT_DIRS[$slug]:-}"
  [[ -n "$profile" ]] || return 1
  printf '%s/private/clients/%s' "$ROOT" "$profile"
}
'''

    if text.count(anchor) != 1:
        raise SystemExit("ERROR: Container-helper anchor not found.")

    text = text.replace(anchor, replacement, 1)

if 'launch_client()' not in text:
    anchor = '''restart_realm() {
  stop_realm "$1" || return 1
  start_realm "$1"
}
'''

    addition = '''restart_realm() {
  stop_realm "$1" || return 1
  start_realm "$1"
}

launch_client() {
  local slug="$1"
  local client_dir client_exe log_dir log_file pid_file

  valid_slug "$slug" || {
    fail "Unknown realm slug: $slug"
    return 1
  }

  check_static || return 1

  if ! client_dir="$(client_profile_dir "$slug")"; then
    fail "No dedicated client profile exists yet for ${NAMES[$slug]}."
    return 1
  fi

  client_exe="$client_dir/Wow.exe"
  log_dir="$ROOT/linux/runtime/$slug/logs"
  log_file="$log_dir/client-launch.log"
  pid_file="$ROOT/linux/runtime/$slug/client.pid"

  [[ -s "$client_exe" ]] || {
    fail "Client executable is missing: $client_exe"
    return 1
  }

  [[ -x "$PROTON" ]] || {
    fail "Proton executable is unavailable: $PROTON"
    return 1
  }

  [[ -d "$PROTON_PREFIX" ]] || {
    fail "Proton prefix is unavailable: $PROTON_PREFIX"
    return 1
  }

  mkdir -p "$log_dir"

  printf 'Launching %s client...\\n' "${NAMES[$slug]}"
  printf '  Client: %s\\n' "$client_exe"
  printf '  Proton: %s\\n' "$PROTON"

  (
    cd "$client_dir" || exit 1

    nohup env \
      STEAM_COMPAT_CLIENT_INSTALL_PATH="$STEAM_ROOT" \
      STEAM_COMPAT_DATA_PATH="$PROTON_PREFIX" \
      STEAM_COMPAT_INSTALL_PATH="$client_dir" \
      STEAM_COMPAT_APP_ID="$WOW_SHORTCUT_APPID" \
      SteamAppId="$WOW_SHORTCUT_APPID" \
      SteamGameId="$WOW_SHORTCUT_APPID" \
      "$PROTON" run "$client_exe" \
      >>"$log_file" 2>&1 &

    printf '%s\\n' "$!" > "$pid_file"
  )

  printf '%s client launch requested.\\n' "${NAMES[$slug]}"
  printf 'Client log: %s\\n' "$log_file"
}
'''

    if text.count(anchor) != 1:
        raise SystemExit("ERROR: restart_realm anchor not found.")

    text = text.replace(anchor, addition, 1)

if 'blaine-realm-control --launch <realm-slug>' not in text:
    anchor = '''  blaine-realm-control --restart <realm-slug>
  blaine-realm-control --logs <realm-slug> [worldserver|database|authserver]
'''

    replacement = '''  blaine-realm-control --restart <realm-slug>
  blaine-realm-control --launch <realm-slug>
  blaine-realm-control --logs <realm-slug> [worldserver|database|authserver]
'''

    if text.count(anchor) != 1:
        raise SystemExit("ERROR: Usage anchor not found.")

    text = text.replace(anchor, replacement, 1)

if '  --launch)' not in text:
    anchor = '''  --logs)
    [[ $# -ge 2 && $# -le 3 ]] || { usage >&2; exit 2; }
'''

    replacement = '''  --launch)
    [[ $# -eq 2 ]] || { usage >&2; exit 2; }
    launch_client "$2"
    ;;
  --logs)
    [[ $# -ge 2 && $# -le 3 ]] || { usage >&2; exit 2; }
'''

    if text.count(anchor) != 1:
        raise SystemExit("ERROR: Command dispatch anchor not found.")

    text = text.replace(anchor, replacement, 1)

path.write_text(text)
PY

chmod 0755 "$SCRIPT"

printf '\n== Validate stage 3 ==\n'

if bash -n "$SCRIPT"; then
  echo "Shell syntax: VALID"
else
  echo "ERROR: Syntax validation failed."
  cp -a "${SCRIPT}.before-client-launch" "$SCRIPT"
  echo "Original script restored."
  exit 1
fi

printf '\n== Client profiles detected ==\n'

for realm in wargoblin arac; do
  CLIENT="$(
    case "$realm" in
      wargoblin) printf '%s/private/clients/worgoblin/Wow.exe' \
        "[local-project-path]" ;;
      arac) printf '%s/private/clients/arac/Wow.exe' \
        "[local-project-path]" ;;
    esac
  )"

  if [ -s "$CLIENT" ]; then
    stat -c "$realm: %s bytes  %n" "$CLIENT"
  else
    echo "$realm: MISSING"
  fi
done

printf '\n== New command installed ==\n'
grep -nE \
  '^client_profile_dir|^launch_client|--launch' \
  "$SCRIPT"

printf '\n== STAGE 3 COMPLETE ==\n'
printf 'Do not test the client yet; paste this output first.\n'
```
