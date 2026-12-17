# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 48, block 1

Raw node: `25b2e853-054a-41ed-aef5-ed425d0f7564`. Local paths withheld where present.

```bash
SCRIPT="[local-home-path]"

printf '\n== CURRENT VERSION ==\n'
grep -n '^VERSION=' "$SCRIPT"

printf '\n== SHELL SYNTAX ==\n'
if bash -n "$SCRIPT"; then
  echo "VALID"
else
  echo "INVALID"
fi

printf '\n== RECENT BACKUPS ==\n'
find [local-home-path] \
  -maxdepth 1 -type f \
  -name 'blaine-realm-control.before-client-launch-*' \
  -printf '%T@  %p\n' 2>/dev/null |
sort -nr |
head -n 5 |
cut -d' ' -f2-

printf '\n== POSSIBLE NEW LAUNCHER CONTENT ==\n'
grep -nE \
  'CLIENT_DIRS|launch_client|start_and_launch|Proton|--launch|3\.1\.0' \
  "$SCRIPT" 2>/dev/null || echo "No launcher changes detected."
```
