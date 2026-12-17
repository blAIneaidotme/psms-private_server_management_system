# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 12, block 1

Raw node: `7967be4d-675e-4677-9ffa-c94de80b2e0a`. Local paths withheld where present.

```bash
{
  echo "================================================================"
  echo "BEGIN REALM WEB START-ALL DIAGNOSTIC"
  echo "================================================================"

  APP_DIR="[local-project-path]"
  PID_FILE="$APP_DIR/realm-web.pid"
  WEB_PID="$(cat "$PID_FILE" 2>/dev/null || true)"

  echo
  echo "== Dashboard process tree =="
  if [[ "$WEB_PID" =~ ^[0-9]+$ ]]; then
    ps -o pid,ppid,stat,etime,wchan:28,command \
      --forest \
      -p "$WEB_PID" \
      $(pgrep -P "$WEB_PID" 2>/dev/null || true) \
      $(pgrep -f 'blaine-realm-control|docker compose|docker start' 2>/dev/null || true) \
      2>/dev/null || true
  else
    echo "No valid dashboard PID found."
  fi

  echo
  echo "== Dashboard log =="
  tail -n 160 "$APP_DIR/realm-web.log" 2>&1 || true

  echo
  echo "== Active Realm Control processes =="
  pgrep -af 'blaine-realm-control|docker compose|docker start|docker inspect' || true

  echo
  echo "== Current container states =="
  [local-home-path] ps -a \
    --filter 'name=blaine-ac-' \
    --format 'table {{.Names}}\t{{.Status}}' \
    2>&1 || true

  echo
  echo "================================================================"
  echo "END REALM WEB START-ALL DIAGNOSTIC"
  echo "================================================================"
}
```
