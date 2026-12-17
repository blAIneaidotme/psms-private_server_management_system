# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### Historical creation or patch payload 6

Raw node `f433841f-511b-4df4-b82c-415dc3022c67`, 11588 characters before path sanitization. Original script literal. Not a runnable current release.

```bash
#!/usr/bin/env bash
set -uo pipefail

VERSION="3.0.0"
ROOT="${BLAINE_AZEROTHCORE_ROOT:-[local-project-path]"
DOCKER="${BLAINE_DOCKER_BIN:-[local-home-path]"
[[ -x "$DOCKER" ]] || DOCKER="docker"

REALMS=(vanilla-wotlk faction-free wargoblin arac ultimate)
declare -A NAMES=(
  [vanilla-wotlk]="Vanilla WotLK"
  [faction-free]="Faction Free"
  [wargoblin]="Wargoblin"
  [arac]="ARAC"
  [ultimate]="Ultimate"
)
declare -A IDS=(
  [vanilla-wotlk]=1
  [faction-free]=2
  [wargoblin]=3
  [arac]=4
  [ultimate]=5
)
declare -A PORTS=(
  [vanilla-wotlk]=8085
  [faction-free]=8086
  [wargoblin]=8087
  [arac]=8088
  [ultimate]=8089
)
declare -A ROLES=(
  [vanilla-wotlk]="canonical Vanilla parent"
  [faction-free]="Faction Free"
  [wargoblin]="Vanilla placeholder; Wargoblin mod pending"
  [arac]="Vanilla placeholder; ARAC mod pending"
  [ultimate]="Vanilla placeholder; combined integration pending"
)

VANILLA_DB="blaine-ac-vanilla-wotlk-database"
VANILLA_AUTH="blaine-ac-vanilla-wotlk-authserver"

pause() { printf '\nPress Enter to continue...'; read -r _ || true; }
fail() { printf 'ERROR: %s\n' "$*" >&2; return 1; }
realm_dir() { printf '%s/linux/containers/%s' "$ROOT" "$1"; }
db_container() { printf 'blaine-ac-%s-database' "$1"; }
world_container() { printf 'blaine-ac-%s-worldserver' "$1"; }

valid_slug() {
  local candidate="${1:-}" slug
  for slug in "${REALMS[@]}"; do
    [[ "$candidate" == "$slug" ]] && return 0
  done
  return 1
}

compose() {
  local slug="$1"; shift
  (cd "$(realm_dir "$slug")" && "$DOCKER" compose -f compose.yaml "$@")
}

container_exists() { "$DOCKER" inspect "$1" >/dev/null 2>&1; }
container_running() {
  [[ "$("$DOCKER" inspect -f '{{.State.Running}}' "$1" 2>/dev/null || true)" == "true" ]]
}
raw_state() { "$DOCKER" inspect -f '{{.State.Status}}' "$1" 2>/dev/null || true; }
raw_health() {
  "$DOCKER" inspect \
    -f '{{if .State.Health}}{{.State.Health.Status}}{{else}}none{{end}}' \
    "$1" 2>/dev/null || true
}

display_state() {
  local c="$1" s h
  if ! container_exists "$c"; then
    printf 'stopped'
    return
  fi
  s="$(raw_state "$c")"
  h="$(raw_health "$c")"
  case "$s" in
    running)
      case "$h" in
        healthy|none|"") printf 'running' ;;
        starting) printf 'starting' ;;
        unhealthy) printf 'unhealthy' ;;
        *) printf 'running/%s' "$h" ;;
      esac
      ;;
    restarting) printf 'restarting' ;;
    paused) printf 'paused' ;;
    *) printf 'stopped' ;;
  esac
}

check_static() {
  [[ -d "$ROOT" ]] || { fail "Project drive is not mounted at $ROOT"; return 1; }
  local slug
  for slug in "${REALMS[@]}"; do
    [[ -f "$(realm_dir "$slug")/compose.yaml" ]] || {
      fail "Missing Compose definition for ${NAMES[$slug]}."
      return 1
    }
  done
}

check_operational() {
  check_static || return 1
  command -v "$DOCKER" >/dev/null 2>&1 || {
    fail "Docker command is unavailable."
    return 1
  }
  "$DOCKER" info >/dev/null 2>&1 || {
    fail "Docker is not running or cannot be reached."
    return 1
  }
}

wait_running() {
  local c="$1" timeout="${2:-120}" i s
  for ((i=0; i<timeout; i++)); do
    container_running "$c" && return 0
    s="$(raw_state "$c")"
    [[ "$s" == "exited" || "$s" == "dead" ]] && return 1
    sleep 1
  done
  return 1
}

wait_healthy() {
  local c="$1" timeout="${2:-120}" i s h
  for ((i=0; i<timeout; i+=2)); do
    s="$(raw_state "$c")"
    h="$(raw_health "$c")"
    [[ "$s" == "running" && ( "$h" == "healthy" || "$h" == "none" || -z "$h" ) ]] &&
      return 0
    [[ "$s" == "exited" || "$s" == "dead" ]] && return 1
    sleep 2
  done
  return 1
}

failure_logs() {
  printf '\nRecent logs for %s:\n' "$1"
  "$DOCKER" logs --tail 80 "$1" 2>&1 || true
}

start_shared() {
  printf 'Starting shared Vanilla database and authentication services...\n'

  if container_exists "$VANILLA_DB"; then
    container_running "$VANILLA_DB" ||
      "$DOCKER" start "$VANILLA_DB" >/dev/null || return 1
  else
    compose vanilla-wotlk up -d --no-build database || return 1
  fi

  wait_healthy "$VANILLA_DB" || {
    failure_logs "$VANILLA_DB"
    fail "Shared Vanilla database did not become healthy."
    return 1
  }

  if container_exists "$VANILLA_AUTH"; then
    container_running "$VANILLA_AUTH" ||
      "$DOCKER" start "$VANILLA_AUTH" >/dev/null || return 1
  else
    compose vanilla-wotlk up -d --no-build authserver || return 1
  fi

  wait_running "$VANILLA_AUTH" 60 || {
    failure_logs "$VANILLA_AUTH"
    fail "Shared authserver did not remain running."
    return 1
  }
}

start_runtime() {
  local slug="$1" world
  world="$(world_container "$slug")"
  printf 'Starting %s...\n' "${NAMES[$slug]}"
  compose "$slug" up -d --no-build worldserver || return 1
  wait_running "$world" 120 || {
    failure_logs "$world"
    fail "${NAMES[$slug]} worldserver did not remain running."
    return 1
  }
}

start_realm() {
  local slug="$1"
  valid_slug "$slug" || { fail "Unknown realm slug: $slug"; return 1; }
  check_operational || return 1
  start_shared || return 1
  start_runtime "$slug" || return 1
  printf '%s is online on port %s.\n' "${NAMES[$slug]}" "${PORTS[$slug]}"
}

derived_running() {
  local slug
  for slug in faction-free wargoblin arac ultimate; do
    container_running "$(world_container "$slug")" && return 0
  done
  return 1
}

stop_service() {
  local slug="$1" service="$2" container="$3"
  if container_exists "$container"; then
    compose "$slug" stop "$service" >/dev/null 2>&1 ||
      "$DOCKER" stop "$container" >/dev/null 2>&1 || true
  fi
}

stop_realm() {
  local slug="$1"
  valid_slug "$slug" || { fail "Unknown realm slug: $slug"; return 1; }
  check_operational || return 1

  printf 'Stopping %s...\n' "${NAMES[$slug]}"
  stop_service "$slug" worldserver "$(world_container "$slug")"

  if [[ "$slug" == "vanilla-wotlk" ]]; then
    if derived_running; then
      printf 'Shared Vanilla services remain online because another realm is running.\n'
    else
      stop_service vanilla-wotlk authserver "$VANILLA_AUTH"
      stop_service vanilla-wotlk database "$VANILLA_DB"
    fi
  else
    stop_service "$slug" database "$(db_container "$slug")"
  fi

  printf '%s is stopped.\n' "${NAMES[$slug]}"
}

restart_realm() {
  stop_realm "$1" || return 1
  start_realm "$1"
}

start_all() {
  local slug
  check_operational || return 1
  start_shared || return 1
  for slug in "${REALMS[@]}"; do
    start_runtime "$slug" || return 1
  done
  printf 'All five realms are online.\n'
}

stop_all() {
  local slug
  check_operational || return 1
  printf 'Stopping all five realms...\n'

  for slug in ultimate arac wargoblin faction-free vanilla-wotlk; do
    stop_service "$slug" worldserver "$(world_container "$slug")"
  done
  for slug in ultimate arac wargoblin faction-free; do
    stop_service "$slug" database "$(db_container "$slug")"
  done
  stop_service vanilla-wotlk authserver "$VANILLA_AUTH"
  stop_service vanilla-wotlk database "$VANILLA_DB"

  printf 'All five realms and shared services are stopped.\n'
}

show_status() {
  local slug
  check_static || return 1

  printf 'blAIne Realm Control %s\n\n' "$VERSION"
  if ! command -v "$DOCKER" >/dev/null 2>&1 ||
     ! "$DOCKER" info >/dev/null 2>&1; then
    printf 'Docker: unavailable\n'
    return 1
  fi

  printf 'Shared infrastructure\n'
  printf '  %-28s %s\n' "Vanilla database" "$(display_state "$VANILLA_DB")"
  printf '  %-28s %s\n' "Authentication server" "$(display_state "$VANILLA_AUTH")"

  printf '\nRealms\n'
  printf '  %-16s %-4s %-6s %-12s %-12s %s\n' \
    "Realm" "ID" "Port" "Database" "Worldserver" "Role"

  for slug in "${REALMS[@]}"; do
    printf '  %-16s %-4s %-6s %-12s %-12s %s\n' \
      "${NAMES[$slug]}" "${IDS[$slug]}" "${PORTS[$slug]}" \
      "$(display_state "$(db_container "$slug")")" \
      "$(display_state "$(world_container "$slug")")" \
      "${ROLES[$slug]}"
  done
}

show_logs() {
  local slug="$1" target="${2:-worldserver}" container
  valid_slug "$slug" || { fail "Unknown realm slug: $slug"; return 1; }
  check_operational || return 1

  case "$target" in
    worldserver) container="$(world_container "$slug")" ;;
    database) container="$(db_container "$slug")" ;;
    authserver) container="$VANILLA_AUTH" ;;
    *) fail "Unknown log target: $target"; return 1 ;;
  esac

  if ! container_exists "$container"; then
    printf '%s is stopped and has no current container object.\n' "$container"
    return 0
  fi

  "$DOCKER" logs --tail 120 "$container" 2>&1
}

select_realm() {
  local choice
  printf '  1) Vanilla WotLK (ID 1, port 8085)\n'
  printf '  2) Faction Free  (ID 2, port 8086)\n'
  printf '  3) Wargoblin     (ID 3, port 8087)\n'
  printf '  4) ARAC          (ID 4, port 8088)\n'
  printf '  5) Ultimate      (ID 5, port 8089)\n'
  printf 'Selection: '
  read -r choice || return 1
  case "$choice" in
    1) SELECTED_REALM=vanilla-wotlk ;;
    2) SELECTED_REALM=faction-free ;;
    3) SELECTED_REALM=wargoblin ;;
    4) SELECTED_REALM=arac ;;
    5) SELECTED_REALM=ultimate ;;
    *) printf 'Invalid realm selection.\n'; return 1 ;;
  esac
}

interactive_logs() {
  local choice target
  select_realm || return 1
  printf '\n  1) Worldserver\n  2) Database\n  3) Shared authserver\nSelection: '
  read -r choice || return 1
  case "$choice" in
    1) target=worldserver ;;
    2) target=database ;;
    3) target=authserver ;;
    *) printf 'Invalid log target.\n'; return 1 ;;
  esac
  show_logs "$SELECTED_REALM" "$target"
}

menu() {
  local action
  while true; do
    clear 2>/dev/null || true
    printf 'blAIne Realm Control\nFive-realm AzerothCore manager — v%s\n' "$VERSION"
    printf 'Shared authentication: Vanilla WotLK only\n\n'
    show_status || true

    printf '\nActions\n'
    printf '  1) Start all five realms\n'
    printf '  2) Stop all five realms\n'
    printf '  3) Start one realm\n'
    printf '  4) Stop one realm\n'
    printf '  5) Restart one realm\n'
    printf '  6) View recent logs\n'
    printf '  7) Refresh status\n'
    printf '  0) Exit\n'
    printf '\nSelect: '
    read -r action || exit 0
    printf '\n'

    case "$action" in
      1) start_all; pause ;;
      2) stop_all; pause ;;
      3) select_realm && start_realm "$SELECTED_REALM"; pause ;;
      4) select_realm && stop_realm "$SELECTED_REALM"; pause ;;
      5) select_realm && restart_realm "$SELECTED_REALM"; pause ;;
      6) interactive_logs; pause ;;
      7) ;;
      0) exit 0 ;;
      *) printf 'Invalid selection.\n'; pause ;;
    esac
  done
}

usage() {
  cat <<'EOF'
Usage:
  blaine-realm-control
  blaine-realm-control --status
  blaine-realm-control --start-all
  blaine-realm-control --stop-all
  blaine-realm-control --start <realm-slug>
  blaine-realm-control --stop <realm-slug>
  blaine-realm-control --restart <realm-slug>
  blaine-realm-control --logs <realm-slug> [worldserver|database|authserver]
  blaine-realm-control --version

Realm slugs:
  vanilla-wotlk
  faction-free
  wargoblin
  arac
  ultimate
EOF
}

case "${1:-}" in
  "") menu ;;
  --status) show_status ;;
  --start-all) start_all ;;
  --stop-all) stop_all ;;
  --start)
    [[ $# -eq 2 ]] || { usage >&2; exit 2; }
    start_realm "$2"
    ;;
  --stop)
    [[ $# -eq 2 ]] || { usage >&2; exit 2; }
    stop_realm "$2"
    ;;
  --restart)
    [[ $# -eq 2 ]] || { usage >&2; exit 2; }
    restart_realm "$2"
    ;;
  --logs)
    [[ $# -ge 2 && $# -le 3 ]] || { usage >&2; exit 2; }
    show_logs "$2" "${3:-worldserver}"
    ;;
  --version) printf 'blAIne Realm Control %s\n' "$VERSION" ;;
  --help|-h) usage ;;
  *) usage >&2; exit 2 ;;
esac

```
