# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 40, block 1

Raw node: `e31c7ed0-8f19-4133-8e7c-d3e39aea7ccd`. Local paths withheld where present.

```bash
printf '\n== INSTALLED REALM CONTROL SCRIPT ==\n'
stat -c '%A  %U:%G  %s bytes  %n' \
  [local-home-path]

sed -n '1,320p' \
  [local-home-path]

printf '\n== REFERENCED LOCAL FILES AND COMMANDS ==\n'
grep -nE \
  '/home/deck|/run/media|Wow\.exe|Steam|steam|client|launch|realm|exec|source|bash|python' \
  [local-home-path]
```
