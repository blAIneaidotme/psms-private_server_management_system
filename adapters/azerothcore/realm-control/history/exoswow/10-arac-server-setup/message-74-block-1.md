# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 74, block 1

Raw node: `1f945df0-e200-4bf3-bbcb-d1e1d9937b91`. Local paths withheld where present.

```bash id="realm-control-stage-5b"
set -e

SCRIPT="[local-project-path]"

printf '\n== Replace direct-Proton launcher ==\n'

python3 - "$SCRIPT" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()

start = text.index("launch_client() {")
end = text.index("\n}\n\nstart_and_launch()", start) + 3

new = r'''launch_client() {
  local slug="$1"
  local profile client_dir client_exe
  local active active_target switch_link
  local steam_bin log_dir log_file

  valid_slug "$slug" || {
    fail "Unknown realm slug: $slug"
    return 1
  }

  check_static || return 1

  profile="${CLIENT_DIRS[$slug]:-}"
  [[ -n "$profile" ]] || {
    fail "No dedicated client profile exists yet for ${NAMES[$slug]}."
    return 1
  }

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

  printf 'Active client profile: %s\n' "${NAMES[$slug]}"
  printf '  Profile: %s\n' "$client_dir"
  printf 'Launching through the existing Steam shortcut...\n'

  nohup "$steam_bin" "steam://rungameid/$WOW_SHORTCUT_APPID" \
    >>"$log_file" 2>&1 &

  printf 'Steam launch requested for %s.\n' "${NAMES[$slug]}"
  printf 'Client log: %s\n' "$log_file"
}'''

path.write_text(text[:start] + new + text[end:])
PY

chmod 0755 "$SCRIPT"

printf '\n== Validate Stage 5B ==\n'

bash -n "$SCRIPT"
echo "Shell syntax: VALID"

printf '\n== Installed launch method ==\n'
grep -nE \
  'active_target=|mv -Tf|pgrep -x Wow.exe|steam://rungameid|PROTON.*run' \
  "$SCRIPT"

printf '\n== Current active profile ==\n'
readlink -f \
  [local-project-path]

printf '\n== STAGE 5B COMPLETE ==\n'
```
