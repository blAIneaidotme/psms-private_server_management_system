# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 20, block 1

Raw node: `5f2e7da0-8ac4-4f8d-821f-a6d581d58d81`. Local paths withheld where present.

```bash
{
  echo "================================================================"
  echo "BEGIN REALM WEB SYSTEMD INSTALL"
  echo "================================================================"

  APP_DIR="[local-project-path]"
  APP="$APP_DIR/realm_web.py"
  OLD_PID_FILE="$APP_DIR/realm-web.pid"
  SERVICE_DIR="$HOME/.config/systemd/user"
  SERVICE_FILE="$SERVICE_DIR/blaine-realm-web.service"

  echo
  echo "== Verify dashboard application =="
  test -f "$APP" || {
    echo "ERROR: Dashboard application not found: $APP"
    exit 1
  }

  python3 -m py_compile "$APP"

  echo
  echo "== Stop temporary nohup dashboard =="
  if [[ -f "$OLD_PID_FILE" ]]; then
    OLD_PID="$(cat "$OLD_PID_FILE" 2>/dev/null || true)"

    if [[ "$OLD_PID" =~ ^[0-9]+$ ]] && kill -0 "$OLD_PID" 2>/dev/null; then
      echo "Stopping temporary dashboard PID $OLD_PID..."
      kill "$OLD_PID" 2>/dev/null || true

      for _ in {1..30}; do
        kill -0 "$OLD_PID" 2>/dev/null || break
        sleep 0.2
      done

      if kill -0 "$OLD_PID" 2>/dev/null; then
        kill -9 "$OLD_PID" 2>/dev/null || true
      fi
    fi

    rm -f "$OLD_PID_FILE"
  fi

  echo
  echo "== Create systemd user service =="
  mkdir -p "$SERVICE_DIR"

  cat > "$SERVICE_FILE" <<'EOF'
[Unit]
Description=blAIne AzerothCore Realm Web Dashboard
After=default.target

[Service]
Type=simple
WorkingDirectory=[local-project-path]
ExecStart=/usr/bin/python3 [local-project-path]
Environment=PYTHONUNBUFFERED=1
Environment=BLAINE_REALM_WEB_HOST=127.0.0.1
Environment=BLAINE_REALM_WEB_PORT=8765
Environment=BLAINE_REALM_CONTROL=[local-home-path]
Environment=BLAINE_DOCKER_BIN=[local-home-path]
Restart=on-failure
RestartSec=5
TimeoutStopSec=15

[Install]
WantedBy=default.target
EOF

  echo
  echo "== Enable and start service =="
  systemctl --user daemon-reload
  systemctl --user enable --now blaine-realm-web.service

  sleep 3

  echo
  echo "== Service status =="
  systemctl --user --no-pager --full status blaine-realm-web.service || true

  echo
  echo "== HTTP verification =="
  curl -fsS http://127.0.0.1:8765/api/status |
    python3 -c '
import json
import sys

data = json.load(sys.stdin)
print("Dashboard API: responding")
print("Controller:", data["controller_version"])
print("Shared authserver:", data["shared"]["authserver"]["state"])

for realm in data["realms"]:
    name = realm["name"]
    state = realm["worldserver"]["state"]
    print(f"{name}: {state}")
'

  echo
  echo "Dashboard URL: http://127.0.0.1:8765"
  echo
  echo "================================================================"
  echo "END REALM WEB SYSTEMD INSTALL"
  echo "================================================================"
}
```
