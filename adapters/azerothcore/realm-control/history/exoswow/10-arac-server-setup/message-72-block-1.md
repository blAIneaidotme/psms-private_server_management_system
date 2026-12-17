# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 72, block 1

Raw node: `301a2e43-83ac-44cf-8673-fcc8b266797f`. Local paths withheld where present.

```bash id="launch-function-audit"
SCRIPT="[local-project-path]"

printf '\n== CURRENT launch_client FUNCTION ==\n'
sed -n '/^launch_client()/,/^}/p' "$SCRIPT"
```
