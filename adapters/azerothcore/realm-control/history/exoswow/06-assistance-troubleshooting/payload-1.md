# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### Historical creation or patch payload 1

Raw node `0464a87b-53ad-4f5a-9ab1-645893c4552f`, 1274 characters before path sanitization. Historical patch file-generation code. Not a runnable current release.

```python
from pathlib import Path
import re, subprocess

path = Path("/mnt/data/clone-vanilla-realm.sh")
text = path.read_text(encoding="utf-8")

text, count1 = re.subn(
    r'''CONFLICTS=\$\(\n.*?\n\)\n\n\[\[ "\$CONFLICTS" == "0" \]\]''',
    '''CONFLICTS=$(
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

[[ "$CONFLICTS" == "0" ]]''',
    text,
    count=1,
    flags=re.S,
)

text, count2 = re.subn(
    r'''REGISTERED=\$\(\n.*?\n\)\n\[\[ "\$REGISTERED" == "1" \]\]''',
    '''REGISTERED=$(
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
[[ "$REGISTERED" == "1" ]]''',
    text,
    count=1,
    flags=re.S,
)

print("patched blocks:", count1, count2)
path.write_text(text, encoding="utf-8")

result = subprocess.run(["bash", "-n", str(path)], capture_output=True, text=True)
print("bash -n:", "PASS" if result.returncode == 0 else "FAIL")
if result.stderr:
    print(result.stderr)

```
