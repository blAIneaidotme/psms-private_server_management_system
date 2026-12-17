# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 68, block 1

Raw node: `f9d07c64-57a5-4390-b971-0ea202585606`. Local paths withheld where present.

```bash
SCRIPT="[local-home-path]"
TARGET="$(readlink -f "$SCRIPT")"
BACKUP="${TARGET}.backup-3.1.0-$(date +%Y%m%d-%H%M%S)"

printf '\n== REALM CONTROL PATHS ==\n'
printf 'Installed link: %s\n' "$SCRIPT"
printf 'Real script:    %s\n' "$TARGET"

printf '\n== CREATE REAL BACKUP ==\n'
cp -L "$SCRIPT" "$BACKUP"
chmod 0755 "$BACKUP"

printf 'Backup: %s\n' "$BACKUP"

printf '\n== VERIFY BACKUP ==\n'
test -f "$BACKUP" && test ! -L "$BACKUP" &&
  echo "Backup is an independent regular file."

cmp -s "$TARGET" "$BACKUP" &&
  echo "Backup exactly matches the current script."

bash -n "$BACKUP" &&
  echo "Backup shell syntax: VALID"

printf '\n== CURRENT SCRIPT STATE ==\n'
grep -n '^VERSION=' "$TARGET"
grep -n 'PROTON.*run' "$TARGET" || true
```
