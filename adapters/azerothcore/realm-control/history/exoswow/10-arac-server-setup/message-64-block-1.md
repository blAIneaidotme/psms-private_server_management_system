# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 64, block 1

Raw node: `99d12b96-bcc8-45b4-8663-7f79f3eba771`. Local paths withheld where present.

```bash id="realm-control-stage-5"
set -e

SCRIPT="[local-home-path]"
BACKUP="${SCRIPT}.before-steam-profile-launch"

printf '\n== Back up current Realm Control 3.1.0 ==\n'

if [ ! -f "$BACKUP" ]; then
  cp -a "$SCRIPT" "$BACKUP"
  echo "Created: $BACKUP"
else
  echo "Existing backup retained: $BACKUP"
fi

printf '\n== Install Steam profile-switching launcher ==\n'

python3 - "$SCRIPT" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()

text = text.replace('VERSION="3.1.0"', 'VERSION="3.1.1"', 1)

old_helper = '''client_profile_dir() {
  local slug="$1" profile="${CLIENT_DIRS[$slug]:-}"
  [[ -n "$profile" ]] || return 1
  printf '%s/private/clients/%s' "$ROOT" "$profile"
}
'''

new_helper = '''client_profile_dir() {
  local slug="$1" profile="${CLIENT_DIRS[$slug]:-}"
  [[ -n "$profile" ]] || return 1
  printf '%s/private/clients/profiles/%s' "$ROOT" "$profile"
}
'''

if old_helper in text:
    text = text.replace(old_helper, new_helper, 1)
elif 'private/clients/profiles/%s' not in text:
    raise SystemExit("ERROR: client_profile_dir function was not found.")

start = text.find('launch_client() {')
end = text.find('\n}\n\nstart_and_launch()', start)

if start == -1 or end == -1:
    raise SystemExit("ERROR: launch_client function boundaries were not found.")

end += 3

new_launch = '''launch_client() {
  local slug="$1"
  local profile client_dir client_exe active active_target
  local switch_link steam_bin log_dir log_file

  valid_slug "$slug" || {
    fail "Unknown realm slug: $slug"
    return 1
  }

  check_static || return 1

  profile="${CLIENT_DIRS[$slug]:-}"

  if [[ -z "$profile" ]]; then
    fail "No dedicated client profile exists yet for ${NAMES[$slug]}."
    return 1
  fi

  client_dir="$(client_profile_dir "$slug")"
  client_exe="$client_dir/Wow.exe"
  active="$ROOT/private/clients/worgoblin"
  active_target="profiles/$profile"
  switch_link="${active}.switch.$$"
  steam_bin="$(command -v steam 2>/dev/null || true)"
  log_dir="$ROOT/linux/runtime/$slug/logs"
  log_file="$log_dir/client-launch.log"

  [[ -s "$client_exe" ]] || {
    fail "Client executable is missing: $client_exe"
    return 1
  }

  [[ -n "$steam_bin" && -x "$steam_bin" ]] || {
    fail "Steam executable is unavailable."
    return 1
  }

  [[ -L "$active" ]] || {
    fail "Active client path is not a symbolic link: $active"
    return 1
  }

  if pgrep -x Wow.exe >/dev/null 2>&1; then
    fail "World of Warcraft is already running. Close it before switching profiles."
    return 1
  fi

  mkdir -p "$log_dir"
  rm -f "$switch_link"

  ln -s "$active_target" "$switch_link"
  mv -Tf "$switch_link" "$active"

  if [[ "$(readlink -f "$active")" != "$(readlink -f "$client_dir")" ]]; then
    fail "Active-client profile switch failed."
    return 1
  fi

  rm -f "$ROOT/linux/runtime/$slug/client.pid"

  printf 'Active client profile: %s\\n' "${NAMES[$slug]}"
  printf '  Profile: %s\\n' "$client_dir"
  printf '  Steam shortcut path: %s/Wow.exe\\n' "$active"

  nohup "$steam_bin" -applaunch "$WOW_SHORTCUT_APPID" \
    >>"$log_file" 2>&1 &

  printf 'Steam launch requested for %s.\\n' "${NAMES[$slug]}"
  printf 'Client log: %s\\n' "$log_file"
}
'''

text = text[:start] + new_launch + text[end:]
path.write_text(text)
PY

chmod 0755 "$SCRIPT"

printf '\n== Validate stage 5 ==\n'

if bash -n "$SCRIPT"; then
  echo "Shell syntax: VALID"
else
  echo "ERROR: Syntax validation failed."
  cp -a "$BACKUP" "$SCRIPT"
  echo "Realm Control 3.1.0 restored."
  exit 1
fi

printf '\n== Installed version ==\n'
"$SCRIPT" --version

printf '\n== Client profile helper ==\n'
sed -n '/^client_profile_dir()/,/^}/p' "$SCRIPT"

printf '\n== Steam launch method ==\n'
grep -nE \
  'active_target=|mv -Tf|pgrep -x Wow.exe|steam_bin=.*command -v steam|-applaunch' \
  "$SCRIPT"

printf '\n== Current active profile remains ==\n'
readlink -f \
  [local-project-path]

printf '\n== STAGE 5 COMPLETE ==\n'
```
