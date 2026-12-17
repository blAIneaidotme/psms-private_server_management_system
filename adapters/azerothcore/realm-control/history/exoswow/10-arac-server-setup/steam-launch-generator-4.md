# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### Historical Steam-launch patch generator — `7324c95c-2cad-458e-9859-706200c37ad3`

3709 characters. Preserve generator instead of guessing Python string escape semantics. 
```python
from pathlib import Path

script = """#!/usr/bin/env bash
set -Eeuo pipefail

SCRIPT="[local-project-path]"
STAMP="$(date +%Y%m%d-%H%M%S)"
BACKUP="${SCRIPT}.before-steam-launch-v2-${STAMP}"

printf '\\n== Validate current Realm Control ==\\n'
test -f "$SCRIPT"
bash -n "$SCRIPT"
grep -q '^VERSION="3\\.1\\.1"$' "$SCRIPT"
grep -q 'PROTON.*run' "$SCRIPT"

printf 'Script: %s\\n' "$SCRIPT"
printf 'Backup: %s\\n' "$BACKUP"

cp -a "$SCRIPT" "$BACKUP"

python3 - "$SCRIPT" <<'PY'
from pathlib import Path
import re
import sys

path = Path(sys.argv[1])
text = path.read_text()

pattern = re.compile(
    r'^launch_client\\(\\) \\{\\n.*?(?=^start_and_launch\\(\\) \\{\\n)',
    re.MULTILINE | re.DOTALL,
)

new_function = r'''launch_client() {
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

  printf 'Active client profile: %s\\n' "${NAMES[$slug]}"
  printf '  Profile: %s\\n' "$client_dir"
  printf 'Launching through the existing Steam shortcut...\\n'

  nohup "$steam_bin" "steam://rungameid/$WOW_SHORTCUT_APPID" \\
    >>"$log_file" 2>&1 &

  printf 'Steam launch requested for %s.\\n' "${NAMES[$slug]}"
  printf 'Client log: %s\\n' "$log_file"
}

'''

updated, count = pattern.subn(new_function, text, count=1)

if count != 1:
    raise SystemExit(
        f"ERROR: expected one launch_client function, replaced {count}."
    )

path.write_text(updated)
PY

chmod 0755 "$SCRIPT"

if ! bash -n "$SCRIPT"; then
  printf 'ERROR: Edited script failed syntax validation. Restoring backup.\\n' >&2
  cp -a "$BACKUP" "$SCRIPT"
  exit 1
fi

if grep -q 'PROTON.*run' "$SCRIPT"; then
  printf 'ERROR: Direct-Proton launch code still exists. Restoring backup.\\n' >&2
  cp -a "$BACKUP" "$SCRIPT"
  exit 1
fi

printf '\\n== Installed Steam launch method ==\\n'
grep -nE \\
  'active_target=|mv -Tf|pgrep -x Wow.exe|steam://rungameid' \\
  "$SCRIPT"

printf '\\n== Current active profile ==\\n'
readlink -f \\
  [local-project-path]

printf '\\n== STEAM PROFILE LAUNCH PATCH COMPLETE ==\\n'
printf 'Rollback backup: %s\\n' "$BACKUP"
"""

path = Path("/mnt/data/patch_blaine_realm_control_steam_launch_v2.sh")
path.write_text(script)
path.chmod(0o755)
print(f"Created {path} ({path.stat().st_size} bytes)")

```
