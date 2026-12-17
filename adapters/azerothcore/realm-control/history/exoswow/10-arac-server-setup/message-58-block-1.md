# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 58, block 1

Raw node: `40565681-659e-4f0a-bd08-aa4dd7da6a9e`. Local paths withheld where present.

```bash id="test-arac-launch"
CONTROL="[local-home-path]"
ROOT="[local-project-path]"

printf '\n== Launch ARAC client through Realm Control ==\n'
"$CONTROL" --launch arac

sleep 5

printf '\n== Recorded client PID ==\n'
cat "$ROOT/linux/runtime/arac/client.pid" 2>/dev/null ||
  echo "No client PID was recorded."

printf '\n== Client process check ==\n'
PID="$(cat "$ROOT/linux/runtime/arac/client.pid" 2>/dev/null || true)"

if [ -n "$PID" ] && kill -0 "$PID" 2>/dev/null; then
  echo "ARAC client process is running: PID $PID"
else
  echo "ARAC client process is not currently running."
fi

printf '\n== Recent client-launch log ==\n'
tail -n 60 "$ROOT/linux/runtime/arac/logs/client-launch.log" 2>/dev/null ||
  echo "No client-launch log exists."
```
