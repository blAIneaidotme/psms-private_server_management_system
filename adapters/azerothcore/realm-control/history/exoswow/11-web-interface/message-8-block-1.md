# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### new message 8, block 1

Raw node: `248e7a40-e99d-4377-858f-eb29040680fd`. Local paths withheld where present.

```bash
{
  echo "================================================================"
  echo "BEGIN REALM WEB DASHBOARD INSTALL"
  echo "================================================================"

  APP_DIR="[local-project-path]"
  APP="$APP_DIR/realm_web.py"
  PID_FILE="$APP_DIR/realm-web.pid"
  LOG_FILE="$APP_DIR/realm-web.log"

  mkdir -p "$APP_DIR"

  cat > "$APP" <<'PY'
#!/usr/bin/env python3

import datetime
import json
import os
import shlex
import shutil
import subprocess
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

HOST = os.environ.get("BLAINE_REALM_WEB_HOST", "127.0.0.1")
PORT = int(os.environ.get("BLAINE_REALM_WEB_PORT", "8765"))

CONTROLLER = os.environ.get(
    "BLAINE_REALM_CONTROL",
    "[local-home-path]",
)

DOCKER = os.environ.get("BLAINE_DOCKER_BIN", "[local-home-path]")
if not os.path.isfile(DOCKER) or not os.access(DOCKER, os.X_OK):
    DOCKER = shutil.which("docker") or "docker"

REALMS = [
    ("vanilla-wotlk", "Vanilla WotLK", 1, 8085),
    ("faction-free", "Faction Free", 2, 8086),
    ("wargoblin", "Worgoblin", 3, 8087),
    ("arac", "ARAC", 4, 8088),
    ("ultimate", "Ultimate", 5, 8089),
]

REALM_SLUGS = {realm[0] for realm in REALMS}
LOG_TARGETS = {"worldserver", "database", "authserver"}

ACTION_LOCK = threading.Lock()


def run_process(command, timeout=300):
    try:
        completed = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=timeout,
            check=False,
            env=os.environ.copy(),
        )
        return {
            "ok": completed.returncode == 0,
            "returncode": completed.returncode,
            "output": completed.stdout.rstrip(),
        }
    except subprocess.TimeoutExpired as exc:
        output = exc.stdout or ""
        if isinstance(output, bytes):
            output = output.decode("utf-8", errors="replace")

        return {
            "ok": False,
            "returncode": 124,
            "output": f"{output}\nOperation timed out.".strip(),
        }
    except Exception as exc:
        return {
            "ok": False,
            "returncode": 1,
            "output": f"{type(exc).__name__}: {exc}",
        }


def run_controller(arguments, timeout=300):
    return run_process([CONTROLLER, *arguments], timeout=timeout)


def inspect_container(container):
    template = (
        "{{.State.Status}}|"
        "{{if .State.Health}}{{.State.Health.Status}}{{else}}none{{end}}|"
        "{{.State.StartedAt}}|"
        "{{.RestartCount}}"
    )

    result = run_process(
        [DOCKER, "inspect", "--format", template, container],
        timeout=15,
    )

    if not result["ok"] or not result["output"]:
        return {
            "container": container,
            "exists": False,
            "status": "missing",
            "health": "none",
            "started_at": None,
            "restart_count": 0,
        }

    parts = result["output"].split("|", 3)
    while len(parts) < 4:
        parts.append("")

    try:
        restart_count = int(parts[3])
    except ValueError:
        restart_count = 0

    return {
        "container": container,
        "exists": True,
        "status": parts[0] or "unknown",
        "health": parts[1] or "none",
        "started_at": parts[2] or None,
        "restart_count": restart_count,
    }


def get_stats(containers):
    stats = {}

    if not containers:
        return stats

    result = run_process(
        [
            DOCKER,
            "stats",
            "--no-stream",
            "--format",
            "{{json .}}",
            *containers,
        ],
        timeout=30,
    )

    if not result["output"]:
        return stats

    for line in result["output"].splitlines():
        try:
            item = json.loads(line)
        except json.JSONDecodeError:
            continue

        name = item.get("Name") or item.get("Container")
        if not name:
            continue

        stats[name] = {
            "cpu": item.get("CPUPerc", "—"),
            "memory": item.get("MemUsage", "—"),
            "memory_percent": item.get("MemPerc", "—"),
            "network": item.get("NetIO", "—"),
            "block_io": item.get("BlockIO", "—"),
            "pids": item.get("PIDs", "—"),
        }

    return stats


def effective_state(info):
    status = info.get("status", "missing")
    health = info.get("health", "none")

    if status == "running":
        if health == "starting":
            return "starting"
        if health == "unhealthy":
            return "unhealthy"
        return "running"

    if status == "restarting":
        return "restarting"

    if status in {"created", "paused", "removing", "dead", "exited"}:
        return "stopped"

    return status


def build_status():
    realm_records = []
    all_container_info = {}

    shared_db_name = "blaine-ac-vanilla-wotlk-database"
    shared_auth_name = "blaine-ac-vanilla-wotlk-authserver"

    relevant_names = {shared_db_name, shared_auth_name}

    for slug, _name, _realm_id, _port in REALMS:
        relevant_names.add(f"blaine-ac-{slug}-database")
        relevant_names.add(f"blaine-ac-{slug}-worldserver")

    for container in sorted(relevant_names):
        all_container_info[container] = inspect_container(container)

    running = [
        name
        for name, info in all_container_info.items()
        if info["status"] == "running"
    ]

    runtime_stats = get_stats(running)

    for info in all_container_info.values():
        info["state"] = effective_state(info)
        info["stats"] = runtime_stats.get(info["container"], {})

    for slug, display_name, realm_id, port in REALMS:
        world_name = f"blaine-ac-{slug}-worldserver"
        database_name = f"blaine-ac-{slug}-database"

        realm_records.append(
            {
                "slug": slug,
                "name": display_name,
                "id": realm_id,
                "port": port,
                "worldserver": all_container_info[world_name],
                "database": all_container_info[database_name],
            }
        )

    shared = {
        "authserver": all_container_info[shared_auth_name],
        "database": all_container_info[shared_db_name],
    }

    return {
        "ok": True,
        "generated_at": datetime.datetime.now(
            datetime.timezone.utc
        ).isoformat(),
        "controller": CONTROLLER,
        "controller_version": run_controller(["--version"], timeout=10)["output"],
        "shared": shared,
        "realms": realm_records,
    }


def parse_management_command(command_text):
    try:
        tokens = shlex.split(command_text)
    except ValueError as exc:
        return None, f"Command parsing error: {exc}"

    if not tokens:
        return None, "Enter a management command."

    first = tokens[0].lower()
    if first.startswith("--"):
        first = first[2:]

    aliases = {
        "status": "status",
        "start-all": "start-all",
        "startall": "start-all",
        "stop-all": "stop-all",
        "stopall": "stop-all",
        "start": "start",
        "stop": "stop",
        "restart": "restart",
        "launch": "launch",
        "start-and-launch": "start-and-launch",
        "logs": "logs",
        "help": "help",
    }

    command = aliases.get(first)
    if not command:
        return None, (
            "Unsupported management command. Use help to see the allowed commands."
        )

    if command == "help":
        return ["help"], None

    if command == "status":
        if len(tokens) != 1:
            return None, "Usage: status"
        return ["--status"], None

    if command in {"start-all", "stop-all"}:
        if len(tokens) != 1:
            return None, f"Usage: {command}"
        return [f"--{command}"], None

    if command in {"start", "stop", "restart", "launch", "start-and-launch"}:
        if len(tokens) != 2:
            return None, f"Usage: {command} <realm-slug>"

        realm = tokens[1].lower()
        if realm not in REALM_SLUGS:
            return None, f"Unknown realm slug: {realm}"

        return [f"--{command}", realm], None

    if command == "logs":
        if len(tokens) not in {2, 3}:
            return None, "Usage: logs <realm-slug> [worldserver|database|authserver]"

        realm = tokens[1].lower()
        target = tokens[2].lower() if len(tokens) == 3 else "worldserver"

        if realm not in REALM_SLUGS:
            return None, f"Unknown realm slug: {realm}"

        if target not in LOG_TARGETS:
            return None, f"Unknown log target: {target}"

        return ["--logs", realm, target], None

    return None, "Unsupported command."


HELP_TEXT = """Allowed management commands:

status
start-all
stop-all
start <realm-slug>
stop <realm-slug>
restart <realm-slug>
launch <realm-slug>
start-and-launch <realm-slug>
logs <realm-slug> [worldserver|database|authserver]

Realm slugs:
  vanilla-wotlk
  faction-free
  wargoblin
  arac
  ultimate

This field deliberately accepts Realm Control management commands only.
It does not execute arbitrary Linux shell commands.
"""


HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>blAIne Realm Control</title>
<style>
:root {
  color-scheme: dark;
  --background: #0b0f15;
  --panel: #141a23;
  --panel-2: #1a2230;
  --border: #2b3647;
  --text: #edf2f7;
  --muted: #98a6b8;
  --green: #45d483;
  --yellow: #f5c451;
  --red: #ef6262;
  --blue: #67a8ff;
  --button: #263247;
  --button-hover: #34445f;
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  background:
    radial-gradient(circle at top right, #152138 0, transparent 38rem),
    var(--background);
  color: var(--text);
  font-family: Inter, ui-sans-serif, system-ui, sans-serif;
}

main {
  width: min(1500px, calc(100% - 32px));
  margin: 24px auto 50px;
}

header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 24px;
  margin-bottom: 22px;
}

h1 {
  margin: 0;
  font-size: clamp(1.8rem, 3vw, 2.7rem);
}

.subtitle {
  color: var(--muted);
  margin-top: 6px;
}

.header-status {
  text-align: right;
  color: var(--muted);
}

.toolbar,
.panel {
  background: rgba(20, 26, 35, 0.94);
  border: 1px solid var(--border);
  border-radius: 14px;
  box-shadow: 0 14px 45px rgba(0, 0, 0, 0.22);
}

.toolbar {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  padding: 14px;
  margin-bottom: 18px;
}

button,
select,
input {
  font: inherit;
}

button {
  border: 1px solid #3a4961;
  background: var(--button);
  color: var(--text);
  padding: 9px 13px;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 650;
}

button:hover:not(:disabled) {
  background: var(--button-hover);
}

button:disabled {
  cursor: not-allowed;
  opacity: 0.42;
}

button.primary {
  border-color: #3472c9;
  background: #24599f;
}

button.danger {
  border-color: #944141;
  background: #762f36;
}

button.success {
  border-color: #318253;
  background: #24663f;
}

.panel {
  padding: 18px;
  margin-bottom: 18px;
}

.panel h2 {
  margin: 0 0 14px;
  font-size: 1.15rem;
}

.shared-grid,
.realm-grid {
  display: grid;
  gap: 12px;
}

.shared-grid {
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
}

.shared-card,
.realm-card {
  background: var(--panel-2);
  border: 1px solid var(--border);
  border-radius: 11px;
  padding: 15px;
}

.realm-grid {
  grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
}

.realm-card {
  display: flex;
  flex-direction: column;
  gap: 13px;
}

.realm-heading {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 14px;
}

.realm-heading h3 {
  margin: 0;
  font-size: 1.18rem;
}

.realm-meta {
  color: var(--muted);
  margin-top: 3px;
  font-size: 0.88rem;
}

.state {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  border-radius: 999px;
  padding: 5px 9px;
  background: #202938;
  font-size: 0.82rem;
  font-weight: 750;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.state::before {
  content: "";
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--muted);
}

.state.running::before {
  background: var(--green);
  box-shadow: 0 0 10px rgba(69, 212, 131, 0.65);
}

.state.starting::before,
.state.restarting::before {
  background: var(--yellow);
  box-shadow: 0 0 10px rgba(245, 196, 81, 0.65);
}

.state.unhealthy::before {
  background: var(--red);
}

.state.stopped::before,
.state.exited::before,
.state.missing::before {
  background: #768397;
}

.stats {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 9px;
}

.stat {
  border: 1px solid #2b3749;
  background: #111722;
  border-radius: 8px;
  padding: 9px;
}

.stat-label {
  color: var(--muted);
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.04em;
}

.stat-value {
  margin-top: 3px;
  font-weight: 700;
  overflow-wrap: anywhere;
}

.controls {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.command-row {
  display: grid;
  grid-template-columns: 180px 1fr auto;
  gap: 9px;
}

select,
input {
  width: 100%;
  border: 1px solid #39465a;
  background: #0f151f;
  color: var(--text);
  border-radius: 8px;
  padding: 10px;
}

pre {
  min-height: 150px;
  max-height: 440px;
  overflow: auto;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
  margin: 14px 0 0;
  border: 1px solid #2d394c;
  border-radius: 9px;
  background: #090d13;
  padding: 14px;
  color: #d9e2ee;
  font-family: "Cascadia Mono", "Liberation Mono", monospace;
  line-height: 1.42;
}

.small {
  color: var(--muted);
  font-size: 0.84rem;
}

.busy-banner {
  display: none;
  padding: 10px 13px;
  margin-bottom: 18px;
  border-radius: 9px;
  border: 1px solid #6f5f2e;
  background: #332b16;
  color: #ffe49a;
}

.busy-banner.visible {
  display: block;
}

@media (max-width: 760px) {
  header {
    align-items: flex-start;
    flex-direction: column;
  }

  .header-status {
    text-align: left;
  }

  .command-row {
    grid-template-columns: 1fr;
  }

  .realm-grid {
    grid-template-columns: 1fr;
  }
}
</style>
</head>
<body>
<main>
  <header>
    <div>
      <h1>blAIne Realm Control</h1>
      <div class="subtitle">AzerothCore multi-realm operations dashboard</div>
    </div>
    <div class="header-status">
      <div id="controllerVersion">Loading controller…</div>
      <div id="lastRefresh">Status has not refreshed yet.</div>
    </div>
  </header>

  <div id="busyBanner" class="busy-banner">
    An operation is running. Controls are temporarily locked.
  </div>

  <section class="toolbar">
    <button class="success" onclick="performAction('start-all')">
      Start All
    </button>
    <button class="danger" onclick="confirmStopAll()">
      Stop All
    </button>
    <button onclick="refreshStatus()">Refresh Status</button>
  </section>

  <section class="panel">
    <h2>Shared Services</h2>
    <div id="sharedServices" class="shared-grid"></div>
  </section>

  <section class="panel">
    <h2>Realms</h2>
    <div id="realms" class="realm-grid"></div>
  </section>

  <section class="panel">
    <h2>Management Command</h2>
    <div class="command-row">
      <select id="commandRealm" onchange="syncCommandExample()">
        <option value="vanilla-wotlk">Vanilla WotLK</option>
        <option value="faction-free">Faction Free</option>
        <option value="wargoblin">Worgoblin</option>
        <option value="arac">ARAC</option>
        <option value="ultimate">Ultimate</option>
      </select>
      <input
        id="commandInput"
        value="status"
        placeholder="Example: restart wargoblin"
        onkeydown="commandKeydown(event)"
      >
      <button class="primary" onclick="runManagementCommand()">Run</button>
    </div>
    <div class="small" style="margin-top:9px">
      Realm Control commands only. Type <strong>help</strong> for the allowlist.
    </div>
    <pre id="commandOutput">Ready.</pre>
  </section>

  <section class="panel">
    <h2>Recent Logs</h2>
    <div class="command-row">
      <select id="logRealm">
        <option value="vanilla-wotlk">Vanilla WotLK</option>
        <option value="faction-free">Faction Free</option>
        <option value="wargoblin">Worgoblin</option>
        <option value="arac">ARAC</option>
        <option value="ultimate">Ultimate</option>
      </select>
      <select id="logTarget">
        <option value="worldserver">Worldserver</option>
        <option value="database">Database</option>
        <option value="authserver">Shared Authserver</option>
      </select>
      <button onclick="loadSelectedLogs()">Load Logs</button>
    </div>
    <pre id="logOutput">Select a realm and log target.</pre>
  </section>
</main>

<script>
let latestStatus = null;
let operationBusy = false;

function escapeHtml(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function stateLabel(info) {
  return info?.state || info?.status || "unknown";
}

function stateClass(info) {
  return stateLabel(info).toLowerCase().replaceAll(" ", "-");
}

function uptime(startedAt, status) {
  if (status !== "running" || !startedAt) return "—";

  const start = new Date(startedAt);
  if (Number.isNaN(start.getTime())) return "—";

  let seconds = Math.max(0, Math.floor((Date.now() - start.getTime()) / 1000));
  const days = Math.floor(seconds / 86400);
  seconds %= 86400;
  const hours = Math.floor(seconds / 3600);
  seconds %= 3600;
  const minutes = Math.floor(seconds / 60);

  if (days > 0) return `${days}d ${hours}h ${minutes}m`;
  if (hours > 0) return `${hours}h ${minutes}m`;
  return `${minutes}m`;
}

function statBlock(label, value) {
  return `
    <div class="stat">
      <div class="stat-label">${escapeHtml(label)}</div>
      <div class="stat-value">${escapeHtml(value || "—")}</div>
    </div>
  `;
}

function sharedCard(title, info) {
  const stats = info.stats || {};
  return `
    <article class="shared-card">
      <div class="realm-heading">
        <div>
          <h3>${escapeHtml(title)}</h3>
          <div class="realm-meta">${escapeHtml(info.container)}</div>
        </div>
        <span class="state ${stateClass(info)}">${escapeHtml(stateLabel(info))}</span>
      </div>
      <div class="stats" style="margin-top:13px">
        ${statBlock("CPU", stats.cpu)}
        ${statBlock("Memory", stats.memory)}
        ${statBlock("Uptime", uptime(info.started_at, info.status))}
        ${statBlock("Restarts", info.restart_count)}
      </div>
    </article>
  `;
}

function realmCard(realm) {
  const world = realm.worldserver;
  const database = realm.database;
  const stats = world.stats || {};
  const running = world.status === "running";
  const stopped = ["stopped", "exited", "missing", "dead"].includes(world.state);

  return `
    <article class="realm-card">
      <div class="realm-heading">
        <div>
          <h3>${escapeHtml(realm.name)}</h3>
          <div class="realm-meta">
            Realm ${escapeHtml(realm.id)} · Port ${escapeHtml(realm.port)}
          </div>
        </div>
        <span class="state ${stateClass(world)}">${escapeHtml(stateLabel(world))}</span>
      </div>

      <div class="stats">
        ${statBlock("CPU", stats.cpu)}
        ${statBlock("Memory", stats.memory)}
        ${statBlock("Uptime", uptime(world.started_at, world.status))}
        ${statBlock("World Restarts", world.restart_count)}
        ${statBlock("Database", stateLabel(database))}
        ${statBlock("Health", world.health === "none" ? "not configured" : world.health)}
      </div>

      <div class="controls">
        <button
          class="success"
          onclick="performAction('start', '${realm.slug}')"
          ${(!stopped || operationBusy) ? "disabled" : ""}
        >Start</button>

        <button
          class="danger"
          onclick="performAction('stop', '${realm.slug}')"
          ${(!running || operationBusy) ? "disabled" : ""}
        >Stop</button>

        <button
          onclick="performAction('restart', '${realm.slug}')"
          ${(!running || operationBusy) ? "disabled" : ""}
        >Restart</button>

        <button
          onclick="loadLogs('${realm.slug}', 'worldserver')"
          ${operationBusy ? "disabled" : ""}
        >Logs</button>

        <button
          onclick="performAction('launch', '${realm.slug}')"
          ${operationBusy ? "disabled" : ""}
        >Launch Client</button>
      </div>
    </article>
  `;
}

function renderStatus(data) {
  latestStatus = data;

  document.getElementById("controllerVersion").textContent =
    data.controller_version || "Realm Control";

  document.getElementById("lastRefresh").textContent =
    `Last refresh: ${new Date().toLocaleTimeString()}`;

  document.getElementById("sharedServices").innerHTML =
    sharedCard("Shared Authentication", data.shared.authserver) +
    sharedCard("Vanilla Shared Database", data.shared.database);

  document.getElementById("realms").innerHTML =
    data.realms.map(realmCard).join("");
}

function setBusy(busy) {
  operationBusy = busy;
  document.getElementById("busyBanner").classList.toggle("visible", busy);

  document.querySelectorAll("button").forEach(button => {
    if (busy) button.disabled = true;
  });

  if (!busy && latestStatus) {
    renderStatus(latestStatus);
  }
}

async function refreshStatus() {
  try {
    const response = await fetch("/api/status", {cache: "no-store"});
    const data = await response.json();

    if (!response.ok || !data.ok) {
      throw new Error(data.output || data.error || "Status request failed.");
    }

    renderStatus(data);
  } catch (error) {
    document.getElementById("commandOutput").textContent =
      `Status error:\n${error}`;
  }
}

async function performAction(action, realm = null) {
  if (operationBusy) return;

  setBusy(true);

  const label = realm ? `${action} ${realm}` : action;
  document.getElementById("commandOutput").textContent =
    `Running: ${label}\n`;

  try {
    const response = await fetch("/api/action", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({action, realm}),
    });

    const data = await response.json();

    document.getElementById("commandOutput").textContent =
      `${data.ok ? "SUCCESS" : "FAILED"}: ${label}\n\n` +
      (data.output || "(No command output)");

    await refreshStatus();
  } catch (error) {
    document.getElementById("commandOutput").textContent =
      `Request error:\n${error}`;
  } finally {
    setBusy(false);
  }
}

function confirmStopAll() {
  const confirmed = window.confirm(
    "Stop all five worldservers, all databases, and the shared authserver?"
  );

  if (confirmed) performAction("stop-all");
}

async function runManagementCommand() {
  if (operationBusy) return;

  const command = document.getElementById("commandInput").value.trim();
  if (!command) return;

  setBusy(true);
  document.getElementById("commandOutput").textContent =
    `Running management command:\n${command}\n\n`;

  try {
    const response = await fetch("/api/command", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({command}),
    });

    const data = await response.json();

    document.getElementById("commandOutput").textContent =
      `${data.ok ? "SUCCESS" : "FAILED"}\n\n` +
      (data.output || "(No command output)");

    await refreshStatus();
  } catch (error) {
    document.getElementById("commandOutput").textContent =
      `Request error:\n${error}`;
  } finally {
    setBusy(false);
  }
}

function commandKeydown(event) {
  if (event.key === "Enter") {
    event.preventDefault();
    runManagementCommand();
  }
}

function syncCommandExample() {
  const realm = document.getElementById("commandRealm").value;
  document.getElementById("commandInput").value = `status`;
  document.getElementById("logRealm").value = realm;
}

async function loadLogs(realm, target) {
  document.getElementById("logRealm").value = realm;
  document.getElementById("logTarget").value = target;
  document.getElementById("logOutput").textContent =
    `Loading ${target} logs for ${realm}…`;

  try {
    const url =
      `/api/logs?realm=${encodeURIComponent(realm)}` +
      `&target=${encodeURIComponent(target)}`;

    const response = await fetch(url, {cache: "no-store"});
    const data = await response.json();

    document.getElementById("logOutput").textContent =
      data.output || "(No log output)";
  } catch (error) {
    document.getElementById("logOutput").textContent =
      `Log request error:\n${error}`;
  }
}

function loadSelectedLogs() {
  loadLogs(
    document.getElementById("logRealm").value,
    document.getElementById("logTarget").value
  );
}

refreshStatus();
setInterval(() => {
  if (!operationBusy) refreshStatus();
}, 8000);
</script>
</body>
</html>
"""


class RealmRequestHandler(BaseHTTPRequestHandler):
    server_version = "blAIneRealmWeb/0.1.0"

    def log_message(self, fmt, *args):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {self.address_string()} {fmt % args}", flush=True)

    def send_json(self, payload, status=200):
        body = json.dumps(payload, indent=2).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def send_html(self, content):
        body = content.encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def read_json_body(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0

        if length <= 0 or length > 65536:
            return {}

        raw = self.rfile.read(length)

        try:
            return json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return {}

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/":
            self.send_html(HTML)
            return

        if parsed.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return

        if parsed.path == "/api/status":
            try:
                self.send_json(build_status())
            except Exception as exc:
                self.send_json(
                    {
                        "ok": False,
                        "error": f"{type(exc).__name__}: {exc}",
                    },
                    status=500,
                )
            return

        if parsed.path == "/api/logs":
            query = parse_qs(parsed.query)
            realm = query.get("realm", [""])[0]
            target = query.get("target", ["worldserver"])[0]

            if realm not in REALM_SLUGS:
                self.send_json(
                    {"ok": False, "output": f"Unknown realm: {realm}"},
                    status=400,
                )
                return

            if target not in LOG_TARGETS:
                self.send_json(
                    {"ok": False, "output": f"Unknown log target: {target}"},
                    status=400,
                )
                return

            result = run_controller(
                ["--logs", realm, target],
                timeout=45,
            )
            self.send_json(result, status=200 if result["ok"] else 500)
            return

        self.send_json(
            {"ok": False, "error": "Not found"},
            status=404,
        )

    def do_POST(self):
        parsed = urlparse(self.path)
        payload = self.read_json_body()

        if parsed.path == "/api/action":
            action = str(payload.get("action", "")).strip().lower()
            realm = payload.get("realm")
            realm = str(realm).strip().lower() if realm is not None else None

            command = None

            if action == "start-all":
                command = ["--start-all"]
            elif action == "stop-all":
                command = ["--stop-all"]
            elif action in {
                "start",
                "stop",
                "restart",
                "launch",
                "start-and-launch",
            }:
                if realm not in REALM_SLUGS:
                    self.send_json(
                        {"ok": False, "output": f"Unknown realm: {realm}"},
                        status=400,
                    )
                    return
                command = [f"--{action}", realm]

            if command is None:
                self.send_json(
                    {"ok": False, "output": f"Unsupported action: {action}"},
                    status=400,
                )
                return

            if not ACTION_LOCK.acquire(blocking=False):
                self.send_json(
                    {
                        "ok": False,
                        "output": "Another server operation is already running.",
                    },
                    status=409,
                )
                return

            try:
                result = run_controller(command, timeout=600)
            finally:
                ACTION_LOCK.release()

            self.send_json(result, status=200 if result["ok"] else 500)
            return

        if parsed.path == "/api/command":
            command_text = str(payload.get("command", "")).strip()
            command, error = parse_management_command(command_text)

            if error:
                self.send_json(
                    {"ok": False, "output": error},
                    status=400,
                )
                return

            if command == ["help"]:
                self.send_json(
                    {
                        "ok": True,
                        "returncode": 0,
                        "output": HELP_TEXT,
                    }
                )
                return

            if not ACTION_LOCK.acquire(blocking=False):
                self.send_json(
                    {
                        "ok": False,
                        "output": "Another server operation is already running.",
                    },
                    status=409,
                )
                return

            try:
                result = run_controller(command, timeout=600)
            finally:
                ACTION_LOCK.release()

            self.send_json(result, status=200 if result["ok"] else 500)
            return

        self.send_json(
            {"ok": False, "error": "Not found"},
            status=404,
        )


def main():
    if not os.path.isfile(CONTROLLER):
        raise SystemExit(f"Realm Control was not found: {CONTROLLER}")

    server = ThreadingHTTPServer((HOST, PORT), RealmRequestHandler)

    print(
        f"blAIne Realm Web listening at http://{HOST}:{PORT}",
        flush=True,
    )
    print(f"Controller: {CONTROLLER}", flush=True)
    print(f"Docker: {DOCKER}", flush=True)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
PY

  chmod 750 "$APP"

  echo
  echo "== Validate Python application =="
  python3 -m py_compile "$APP"

  echo
  echo "== Stop prior prototype process, if present =="
  if [[ -f "$PID_FILE" ]]; then
    OLD_PID="$(cat "$PID_FILE" 2>/dev/null || true)"
    if [[ "$OLD_PID" =~ ^[0-9]+$ ]]; then
      kill "$OLD_PID" 2>/dev/null || true
      sleep 1
    fi
    rm -f "$PID_FILE"
  fi

  echo
  echo "== Start dashboard =="
  nohup python3 "$APP" >"$LOG_FILE" 2>&1 &
  NEW_PID=$!
  printf '%s\n' "$NEW_PID" > "$PID_FILE"

  sleep 2

  echo "PID: $NEW_PID"
  echo "URL: http://127.0.0.1:8765"
  echo "Log: $LOG_FILE"

  echo
  echo "== Verify process =="
  ps -p "$NEW_PID" -o pid=,stat=,etime=,command=

  echo
  echo "== Verify HTTP status endpoint =="
  curl -fsS http://127.0.0.1:8765/api/status |
    python3 -m json.tool |
    head -n 120

  echo
  echo "== Open dashboard =="
  xdg-open http://127.0.0.1:8765 >/dev/null 2>&1 || true

  echo
  echo "================================================================"
  echo "END REALM WEB DASHBOARD INSTALL"
  echo "================================================================"
}
```
