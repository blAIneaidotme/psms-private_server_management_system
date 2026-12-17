# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 16, block 1

Raw node: `0b75591f-8fcc-4d20-a300-cc8b7c1d2380`. Local paths withheld where present.

```bash
curl -fsS http://127.0.0.1:8765/api/status | python3 - <<'PY'
import json
import sys

data = json.load(sys.stdin)

print("Controller:", data["controller_version"])
print("Shared authserver:", data["shared"]["authserver"]["state"])

for realm in data["realms"]:
    print(
        f'{realm["name"]}: '
        f'{realm["worldserver"]["state"]} | '
        f'Database: {realm["database"]["state"]}'
    )
PY
```
