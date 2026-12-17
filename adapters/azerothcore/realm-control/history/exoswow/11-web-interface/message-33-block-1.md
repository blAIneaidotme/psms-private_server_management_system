# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 33, block 1

Raw node: `039ecfaf-0b36-4366-9538-2ebdc6fbe027`. Local paths withheld where present.

```bash
{
  echo "================================================================"
  echo "BEGIN DASHBOARD BROWSER HANDLER AUDIT"
  echo "================================================================"

  echo
  echo "== Dashboard service =="
  systemctl --user is-active blaine-realm-web.service
  curl -fsS http://127.0.0.1:8765/api/status >/dev/null &&
    echo "Dashboard API: responding" ||
    echo "Dashboard API: NOT responding"

  echo
  echo "== Current web-browser association =="
  xdg-settings get default-web-browser 2>&1 || true
  xdg-mime query default x-scheme-handler/http 2>&1 || true
  xdg-mime query default x-scheme-handler/https 2>&1 || true

  echo
  echo "== Installed browser commands =="
  for command in \
    google-chrome-stable google-chrome chromium chromium-browser \
    firefox flatpak
  do
    command -v "$command" 2>/dev/null || true
  done

  echo
  echo "== Relevant Flatpak applications =="
  flatpak list --app \
    --columns=application,name 2>/dev/null |
    grep -Ei 'chrome|chromium|firefox|brave|vivaldi|edge|browser' || true

  echo
  echo "== Existing dashboard launcher =="
  sed -n '1,120p' \
    "$HOME/.local/share/applications/blaine-realm-web.desktop" \
    2>&1 || true

  echo
  echo "================================================================"
  echo "END DASHBOARD BROWSER HANDLER AUDIT"
  echo "================================================================"
}
```
