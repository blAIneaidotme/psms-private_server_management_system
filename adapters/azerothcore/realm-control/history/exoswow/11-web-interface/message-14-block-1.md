# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 14, block 1

Raw node: `50b97dbc-a0b7-427d-aabe-835340495046`. Local paths withheld where present.

```bash
{
  echo "================================================================"
  echo "BEGIN REALM WEB LIVE-STATUS FIX"
  echo "================================================================"

  APP_DIR="[local-project-path]"
  APP="$APP_DIR/realm_web.py"
  PID_FILE="$APP_DIR/realm-web.pid"
  LOG_FILE="$APP_DIR/realm-web.log"

  python3 - <<'PY'
from pathlib import Path

path = Path(
    "[local-project-path]"
    "private/control-web/realm_web.py"
)

text = path.read_text(encoding="utf-8")

old_busy = '''function setBusy(busy) {
  operationBusy = busy;
  document.getElementById("busyBanner").classList.toggle("visible", busy);

  document.querySelectorAll("button").forEach(button => {
    if (busy) button.disabled = true;
  });

  if (!busy && latestStatus) {
    renderStatus(latestStatus);
  }
}'''

new_busy = '''function setBusy(busy) {
  operationBusy = busy;

  const banner = document.getElementById("busyBanner");
  banner.classList.toggle("visible", busy);
  banner.textContent = busy
    ? "A server operation is running. Live status continues updating below."
    : "";

  document.querySelectorAll("button").forEach(button => {
    button.disabled = busy;
  });

  if (latestStatus) {
    renderStatus(latestStatus);
  }
}'''

old_poll = '''setInterval(() => {
  if (!operationBusy) refreshStatus();
}, 8000);'''

new_poll = '''setInterval(() => {
  refreshStatus();
}, 3000);'''

if old_busy not in text:
    raise SystemExit("ERROR: setBusy function was not found exactly as expected.")

if old_poll not in text:
    raise SystemExit("ERROR: status polling block was not found exactly as expected.")

text = text.replace(old_busy, new_busy, 1)
text = text.replace(old_poll, new_poll, 1)

path.write_text(text, encoding="utf-8")
print("Dashboard JavaScript patched successfully.")
PY

  echo
  echo "== Validate application =="
  python3 -m py_compile "$APP"

  echo
  echo "== Restart dashboard =="
  OLD_PID="$(cat "$PID_FILE" 2>/dev/null || true)"

  if [[ "$OLD_PID" =~ ^[0-9]+$ ]]; then
    kill "$OLD_PID" 2>/dev/null || true

    for _ in {1..20}; do
      kill -0 "$OLD_PID" 2>/dev/null || break
      sleep 0.2
    done
  fi

  nohup python3 "$APP" >"$LOG_FILE" 2>&1 &
  NEW_PID=$!
  printf '%s\n' "$NEW_PID" >"$PID_FILE"

  sleep 2

  echo
  echo "== Verify dashboard =="
  ps -p "$NEW_PID" -o pid=,stat=,etime=,command=
  curl -fsS http://127.0.0.1:8765/api/status |
    python3 -c '
import json, sys
data = json.load(sys.stdin)
print("Controller:", data["controller_version"])
print("Shared authserver:", data["shared"]["authserver"]["state"])
for realm in data["realms"]:
    print(f"{realm['name']}: {realm['worldserver']['state']}")
'

  echo
  echo "== Reload dashboard =="
  xdg-open http://127.0.0.1:8765 >/dev/null 2>&1 || true

  echo
  echo "================================================================"
  echo "END REALM WEB LIVE-STATUS FIX"
  echo "================================================================"
}
```
