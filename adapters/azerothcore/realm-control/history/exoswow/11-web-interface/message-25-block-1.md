# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 25, block 1

Raw node: `5e10599c-8c37-494c-8f77-6fe12ebe22a6`. Local paths withheld where present.

```bash
{
  echo "================================================================"
  echo "BEGIN ARAC STARTUP DIAGNOSTIC"
  echo "================================================================"

  echo
  echo "== Realm Control status =="
  [local-home-path] --status 2>&1 || true

  echo
  echo "== ARAC container states =="
  [local-home-path] ps -a \
    --filter 'name=blaine-ac-arac-' \
    --format 'table {{.Names}}\t{{.Status}}\t{{.Image}}' \
    2>&1 || true

  echo
  echo "== ARAC worldserver recent logs =="
  [local-home-path] \
    --logs arac worldserver 2>&1 || true

  echo
  echo "== ARAC database recent logs =="
  [local-home-path] \
    --logs arac database 2>&1 || true

  echo
  echo "================================================================"
  echo "END ARAC STARTUP DIAGNOSTIC"
  echo "================================================================"
}
```
