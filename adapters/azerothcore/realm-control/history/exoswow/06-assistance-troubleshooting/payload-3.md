# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### Historical creation or patch payload 3

Raw node `74a91f95-b795-4340-b3c3-e6b55e43b7e4`, 1755 characters before path sanitization. Historical patch file-generation code. Not a runnable current release.

```python
from pathlib import Path
import subprocess

path = Path("/mnt/data/clone-vanilla-realm.sh")
text = path.read_text(encoding="utf-8")

old = '''CONFLICTS=$(
  "$DOCKER" exec "$VAN_DB_CONTAINER" \\
    sh -lc 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD" -Nse "
      SELECT COUNT(*)
      FROM acore_auth.realmlist
      WHERE id = '"$REALM_ID"'
         OR name = '\\'''"$REALM_NAME"'\\'
         OR port = '"$HOST_PORT"';
    "' 2>/dev/null
)
'''

new = '''CONFLICTS=$(
  "$DOCKER" exec -i "$VAN_DB_CONTAINER" \\
    sh -lc 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD" -Nse' \\
    2>/dev/null <<SQL
SELECT COUNT(*)
FROM acore_auth.realmlist
WHERE id = $REALM_ID
   OR name = '$REALM_NAME'
   OR port = $HOST_PORT;
SQL
)
'''

if old not in text:
    raise SystemExit("Preflight query block not found")
text = text.replace(old, new, 1)

old = '''REGISTERED=$(
  "$DOCKER" exec "$VAN_DB_CONTAINER" \\
    sh -lc 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD" -Nse "
      SELECT COUNT(*)
      FROM acore_auth.realmlist
      WHERE id = '"$REALM_ID"'
        AND name = '\\'''"$REALM_NAME"'\\'
        AND port = '"$HOST_PORT"';
    "' 2>/dev/null
)
'''

new = '''REGISTERED=$(
  "$DOCKER" exec -i "$VAN_DB_CONTAINER" \\
    sh -lc 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD" -Nse' \\
    2>/dev/null <<SQL
SELECT COUNT(*)
FROM acore_auth.realmlist
WHERE id = $REALM_ID
  AND name = '$REALM_NAME'
  AND port = $HOST_PORT;
SQL
)
'''

if old not in text:
    raise SystemExit("Registration verification block not found")
text = text.replace(old, new, 1)

path.write_text(text, encoding="utf-8")
result = subprocess.run(["bash", "-n", str(path)], capture_output=True, text=True)
print("bash -n:", "PASS" if result.returncode == 0 else "FAIL")
if result.stderr:
    print(result.stderr)

```
