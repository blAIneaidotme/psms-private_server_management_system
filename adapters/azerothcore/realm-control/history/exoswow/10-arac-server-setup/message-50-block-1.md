# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 50, block 1

Raw node: `0254184a-8cdd-41aa-b063-8a91989f0749`. Local paths withheld where present.

```bash id="realm-control-stage-1"
set -e

SCRIPT="[local-home-path]"
BACKUP="${SCRIPT}.before-client-launch"

printf '\n== Create stable backup ==\n'

if [ ! -f "$BACKUP" ]; then
  cp -a "$SCRIPT" "$BACKUP"
  echo "Created: $BACKUP"
else
  echo "Existing backup retained: $BACKUP"
fi

printf '\n== Add launcher configuration ==\n'

python3 - "$SCRIPT" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()

if 'STEAM_ROOT="${BLAINE_STEAM_ROOT' not in text:
    anchor = '[[ -x "$DOCKER" ]] || DOCKER="docker"\n'

    addition = '''[[ -x "$DOCKER" ]] || DOCKER="docker"

STEAM_ROOT="${BLAINE_STEAM_ROOT:-$HOME/.local/share/Steam}"
WOW_SHORTCUT_APPID="${BLAINE_WOW_APPID:-[private-shortcut-id]}"
PROTON="${BLAINE_PROTON_BIN:-$STEAM_ROOT/steamapps/common/Proton - Experimental/proton}"
PROTON_PREFIX="${BLAINE_PROTON_PREFIX:-$STEAM_ROOT/steamapps/compatdata/$WOW_SHORTCUT_APPID}"
'''

    if text.count(anchor) != 1:
        raise SystemExit("ERROR: Docker configuration anchor not found.")

    text = text.replace(anchor, addition, 1)

if 'declare -A CLIENT_DIRS=' not in text:
    anchor = '''declare -A ROLES=(
  [vanilla-wotlk]="canonical Vanilla parent"
  [faction-free]="Faction Free"
  [wargoblin]="Vanilla placeholder; Wargoblin mod pending"
  [arac]="Vanilla placeholder; ARAC mod pending"
  [ultimate]="Vanilla placeholder; combined integration pending"
)
'''

    replacement = '''declare -A ROLES=(
  [vanilla-wotlk]="canonical Vanilla parent"
  [faction-free]="Faction Free"
  [wargoblin]="Worgoblin operational"
  [arac]="ARAC operational; in-game validation pending"
  [ultimate]="Vanilla placeholder; combined integration pending"
)

declare -A CLIENT_DIRS=(
  [wargoblin]="worgoblin"
  [arac]="arac"
)
'''

    if text.count(anchor) != 1:
        raise SystemExit("ERROR: Realm-role anchor not found.")

    text = text.replace(anchor, replacement, 1)

path.write_text(text)
PY

chmod 0755 "$SCRIPT"

printf '\n== Validate stage 1 ==\n'

bash -n "$SCRIPT"
echo "Shell syntax: VALID"

grep -nE \
  '^STEAM_ROOT=|^WOW_SHORTCUT_APPID=|^PROTON=|^PROTON_PREFIX=|CLIENT_DIRS|Worgoblin operational|ARAC operational' \
  "$SCRIPT"

printf '\n== STAGE 1 COMPLETE ==\n'
```
