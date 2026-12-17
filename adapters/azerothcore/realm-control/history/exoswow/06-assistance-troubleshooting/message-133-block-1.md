# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 133, block 1

Raw node: `86c4e059-0300-447a-aff9-2812f0b26835`. Local paths withheld where present.

```bash
set -euo pipefail

SRC="$(
  find "$HOME/Downloads" \
    -maxdepth 1 \
    -type f \
    -name 'install-blaine-realm-control-v3*.sh' \
    -printf '%T@ %p\n' |
  sort -nr |
  head -1 |
  cut -d' ' -f2-
)"

[[ -n "$SRC" && -f "$SRC" ]] || {
  echo "ERROR: v3 installer not found in $HOME/Downloads"
  exit 1
}

chmod +x "$SRC"
"$SRC"
```
