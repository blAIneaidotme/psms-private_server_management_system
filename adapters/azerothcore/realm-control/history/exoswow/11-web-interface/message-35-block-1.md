# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 35, block 1

Raw node: `406f03e1-8fcb-4f79-bcf4-a4537353c1da`. Local paths withheld where present.

```bash
{
  echo "================================================================"
  echo "BEGIN DASHBOARD CHROME LAUNCHER FIX"
  echo "================================================================"

  SCRIPT="$HOME/.local/bin/blaine-realm-web-open"
  APP_FILE="$HOME/.local/share/applications/blaine-realm-web.desktop"
  DESKTOP_FILE="$HOME/Desktop/blaine-realm-web.desktop"

  echo
  echo "== Replace launcher script =="

  cat > "$SCRIPT" <<'EOF'
#!/usr/bin/env bash
set -u

SERVICE="blaine-realm-web.service"
URL="http://127.0.0.1:8765"

systemctl --user start "$SERVICE"

for _ in {1..40}; do
  if curl -fsS "$URL/api/status" >/dev/null 2>&1; then
    setsid flatpak run com.google.Chrome --new-window "$URL" \
      >/dev/null 2>&1 < /dev/null &
    exit 0
  fi

  sleep 0.5
done

MESSAGE="The blAIne Realm Dashboard service started, but the web interface did not respond at:

$URL

Check it with:

systemctl --user status $SERVICE"

if command -v kdialog >/dev/null 2>&1; then
  kdialog --error "$MESSAGE"
else
  printf '%s\n' "$MESSAGE" >&2
fi

exit 1
EOF

  chmod 750 "$SCRIPT"

  echo
  echo "== Replace application launcher =="

  mkdir -p "$HOME/.local/share/applications" "$HOME/Desktop"

  cat > "$APP_FILE" <<EOF
[Desktop Entry]
Type=Application
Version=1.0
Name=blAIne Realm Dashboard
Comment=Start and open the AzerothCore realm dashboard
Exec=$SCRIPT
Icon=com.google.Chrome
Terminal=false
Categories=Game;System;
StartupNotify=false
X-KDE-SubstituteUID=false
EOF

  cp "$APP_FILE" "$DESKTOP_FILE"
  chmod 755 "$DESKTOP_FILE"
  gio set "$DESKTOP_FILE" metadata::trusted true 2>/dev/null || true

  update-desktop-database "$HOME/.local/share/applications" \
    >/dev/null 2>&1 || true

  echo
  echo "== Verify service and API =="
  systemctl --user is-active blaine-realm-web.service
  curl -fsS http://127.0.0.1:8765/api/status >/dev/null &&
    echo "Dashboard API: responding"

  echo
  echo "== Test corrected launcher =="
  "$SCRIPT"

  echo
  echo "Application launcher:"
  echo "  blAIne Realm Dashboard"
  echo
  echo "Desktop shortcut:"
  echo "  $DESKTOP_FILE"

  echo
  echo "================================================================"
  echo "END DASHBOARD CHROME LAUNCHER FIX"
  echo "================================================================"
}
```
