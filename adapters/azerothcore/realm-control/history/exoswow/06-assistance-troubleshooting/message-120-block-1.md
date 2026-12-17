# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 120, block 1

Raw node: `7c8eeff7-dfbe-4d83-9773-238d68b7d58d`. Local paths withheld where present.

```bash
set -euo pipefail

ROOT=[local-project-path]
SRC="$HOME/Downloads/blaine-realm-control-v2.sh"
PROJECT="$ROOT/linux/tools/blaine-realm-control"
LOCAL="$HOME/.local/bin/blaine-realm-control"

[[ -f "$SRC" ]] || {
  echo "ERROR: Downloaded file not found at $SRC"
  exit 1
}

mkdir -p \
  "$ROOT/linux/tools" \
  "$ROOT/private/backups/realm-control" \
  "$HOME/.local/bin"

if [[ -e "$LOCAL" || -L "$LOCAL" ]]; then
  cp -aL "$LOCAL" \
    "$ROOT/private/backups/realm-control/blaine-realm-control.$(date +%Y%m%d-%H%M%S).bak"
fi

install -m700 "$SRC" "$PROJECT"

rm -f "$LOCAL"
ln -s "$PROJECT" "$LOCAL"

bash -n "$PROJECT"
"$LOCAL" --version

echo "REALM CONTROL UPDATE: PASS"
```
