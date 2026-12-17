# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 31, block 1

Raw node: `0252dd3b-03f1-43d6-9423-8182806dbf10`. Local paths withheld where present.

```bash
{
  echo "================================================================"
  echo "BEGIN REALM DASHBOARD LAUNCHER INSTALL"
  echo "================================================================"

  BIN_DIR="$HOME/.local/bin"
  APP_DIR="$HOME/.local/share/applications"
  SCRIPT="$BIN_DIR/blaine-realm-web-open"
  DESKTOP_FILE="$APP_DIR/blaine-realm-web.desktop"

  mkdir -p "$BIN_DIR" "$APP_DIR"

  cat > "$SCRIPT" <<'EOF'
#!/usr/bin/env bash
set -u

SERVICE="blaine-realm-web.service"
URL="http://127.0.0.1:8765"

systemctl --user start "$SERVICE"

for _ in {1..30}; do
  if curl -fsS "$URL/api/status" >/dev/null 2>&1; then
    xdg-open "$URL" >/dev/null 2>&1 &
    exit 0
  fi

  sleep 0.5
done

MESSAGE="The blAIne Realm Dashboard did not become available.

Check the service with:

systemctl --user status $SERVICE"

if command -v kdialog >/dev/null 2>&1; then
  kdialog --error "$MESSAGE"
else
  printf '%s\n' "$MESSAGE" >&2
fi

exit 1
EOF

  chmod 750 "$SCRIPT"

  cat > "$DESKTOP_FILE" <<EOF
[Desktop Entry]
Type=Application
Name=blAIne Realm Dashboard
Comment=Start and open the AzerothCore realm control dashboard
Exec=$SCRIPT
Icon=applications-system
Terminal=false
Categories=Game;System;
StartupNotify=true
EOF

  chmod 644 "$DESKTOP_FILE"

  command -v update-desktop-database >/dev/null 2>&1 &&
    update-desktop-database "$APP_DIR" >/dev/null 2>&1 || true

  echo
  echo "== Verify launcher files =="
  ls -l "$SCRIPT" "$DESKTOP_FILE"

  echo
  echo "== Test launcher =="
  "$SCRIPT"

  echo
  echo "Launcher installed as:"
  echo "  blAIne Realm Dashboard"
  echo
  echo "It should appear in the KDE application launcher."
  echo "You can pin it to the taskbar or add it to the desktop."
  echo
  echo "================================================================"
  echo "END REALM DASHBOARD LAUNCHER INSTALL"
  echo "================================================================"
}
```
