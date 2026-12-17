# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 6, block 1

Raw node: `c20066d4-ef5f-4973-b46f-be8e2b356fff`. Local paths withheld where present.

```bash
{
  echo "================================================================"
  echo "BEGIN REALM CONTROL INTERFACE AUDIT"
  echo "================================================================"

  CONTROL="[local-home-path]"

  echo
  echo "== Installed controller =="
  ls -l "$CONTROL"
  head -n 12 "$CONTROL"

  echo
  echo "== Help output =="
  "$CONTROL" --help 2>&1 || true

  echo
  echo "== Command and action definitions =="
  grep -nEi \
    'start|stop|restart|status|logs|launch|authserver|worldserver|case |--[a-z]' \
    "$CONTROL" | head -n 260

  echo
  echo "================================================================"
  echo "END REALM CONTROL INTERFACE AUDIT"
  echo "================================================================"
}
```
