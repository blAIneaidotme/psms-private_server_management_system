# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### Historical creation or patch payload 4

Raw node `7bf9bfdf-49e6-4f8b-97bc-eada49678201`, 14065 characters before path sanitization. Original script literal. Not a runnable current release.

```bash
#!/usr/bin/env bash
set -Eeuo pipefail
umask 077

ROOT="[local-project-path]"
PROJECT_CONTROL="$ROOT/linux/tools/blaine-realm-control"
LOCAL_CONTROL="$HOME/.local/bin/blaine-realm-control"
DESKTOP_FILE="$HOME/Desktop/blAIne Realm Control.desktop"
STAMP="$(date +%Y%m%d-%H%M%S)"

[[ -d "$ROOT" ]] || {
  echo "ERROR: AzerothCore project drive is not mounted at:"
  echo "  $ROOT"
  exit 1
}

mkdir -p \
  "$ROOT/linux/tools" \
  "$HOME/.local/bin" \
  "$HOME/Desktop" \
  "$ROOT/private/backups/realm-control"

for existing in "$PROJECT_CONTROL" "$LOCAL_CONTROL" "$DESKTOP_FILE"; do
  if [[ -e "$existing" || -L "$existing" ]]; then
    name="$(basename "$existing")"
    cp -aL -- "$existing" \
      "$ROOT/private/backups/realm-control/${name}.${STAMP}.bak"
  fi
done

cat > "$PROJECT_CONTROL" <<'CONTROL_SCRIPT'
#!/usr/bin/env bash
set -uo pipefail

VERSION="2.0.0"
ROOT="[local-project-path]"
DOCKER="[local-home-path]"
[[ -x "$DOCKER" ]] || DOCKER="docker"

REALM_SLUGS=(
  "vanilla-wotlk"
  "faction-free"
  "wargoblin"
  "arac"
  "ultimate"
)

declare -A REALM_NAMES=(
  ["vanilla-wotlk"]="Vanilla WotLK"
  ["faction-free"]="Faction Free"
  ["wargoblin"]="Wargoblin"
  ["arac"]="ARAC"
  ["ultimate"]="Ultimate"
)

declare -A REALM_IDS=(
  ["vanilla-wotlk"]="1"
  ["faction-free"]="2"
  ["wargoblin"]="3"
  ["arac"]="4"
  ["ultimate"]="5"
)

declare -A REALM_PORTS=(
  ["vanilla-wotlk"]="8085"
  ["faction-free"]="8086"
  ["wargoblin"]="8087"
  ["arac"]="8088"
  ["ultimate"]="8089"
)

declare -A REALM_NOTES=(
  ["vanilla-wotlk"]="canonical Vanilla parent"
  ["faction-free"]="Faction Free"
  ["wargoblin"]="Vanilla placeholder; Wargoblin mod pending"
  ["arac"]="Vanilla placeholder; ARAC mod pending"
  ["ultimate"]="Vanilla placeholder; combined integration pending"
)

VANILLA_DB="blaine-ac-vanilla-wotlk-database"
VANILLA_AUTH="blaine-ac-vanilla-wotlk-authserver"

RED=$'\033[31m'
GREEN=$'\033[32m'
YELLOW=$'\033[33m'
CYAN=$'\033[36m'
BOLD=$'\033[1m'
RESET=$'\033[0m'

pause() {
  printf '\nPress Enter to continue...'
  read -r _
}

header() {
  clear
  printf '%s\n' "${BOLD}${CYAN}blAIne Realm Control${RESET}"
  printf '%s\n' "AzerothCore five-realm local manager — v${VERSION}"
  printf '%s\n\n' "Shared authentication: Vanilla WotLK only"
}

fail() {
  printf '%s\n' "${RED}ERROR:${RESET} $*" >&2
  return 1
}

realm_dir() {
  printf '%s/linux/containers/%s' "$ROOT" "$1"
}

realm_compose() {
  local slug="$1"
  shift
  local dir
  dir="$(realm_dir "$slug")"

  (
    cd "$dir" &&
    "$DOCKER" compose -f compose.yaml "$@"
  )
}

database_container() {
  printf 'blaine-ac-%s-database' "$1"
}

world_container() {
  printf 'blaine-ac-%s-worldserver' "$1"
}

container_exists() {
  "$DOCKER" inspect "$1" >/dev/null 2>&1
}

container_running() {
  [[ "$("$DOCKER" inspect -f '{{.State.Running}}' "$1" 2>/dev/null || true)" == "true" ]]
}

container_state() {
  "$DOCKER" inspect -f '{{.State.Status}}' "$1" 2>/dev/null || printf 'missing'
}

container_health() {
  "$DOCKER" inspect \
    -f '{{if .State.Health}}{{.State.Health.Status}}{{else}}none{{end}}' \
    "$1" 2>/dev/null || printf 'missing'
}

check_prerequisites() {
  command -v "$DOCKER" >/dev/null 2>&1 ||
    fail "Docker command is unavailable: $DOCKER"

  [[ -d "$ROOT" ]] ||
    fail "Project drive is not mounted at $ROOT"

  local slug compose
  for slug in "${REALM_SLUGS[@]}"; do
    compose="$(realm_dir "$slug")/compose.yaml"
    [[ -f "$compose" ]] ||
      fail "Missing realm Compose file: $compose"
  done

  "$DOCKER" info >/dev/null 2>&1 ||
    fail "Docker is not running or is unavailable."
}

wait_for_running() {
  local container="$1"
  local timeout="${2:-60}"
  local elapsed=0

  while (( elapsed < timeout )); do
    if container_running "$container"; then
      return 0
    fi

    local state
    state="$(container_state "$container")"

    if [[ "$state" == "exited" || "$state" == "dead" ]]; then
      fail "$container exited before reaching a running state."
      return 1
    fi

    sleep 1
    ((elapsed++))
  done

  fail "$container did not remain running within ${timeout}s."
}

wait_for_healthy() {
  local container="$1"
  local timeout="${2:-120}"
  local elapsed=0
  local state health

  while (( elapsed < timeout )); do
    state="$(container_state "$container")"
    health="$(container_health "$container")"

    if [[ "$state" == "running" &&
          ( "$health" == "healthy" || "$health" == "none" ) ]]; then
      return 0
    fi

    if [[ "$state" == "exited" || "$state" == "dead" ]]; then
      fail "$container exited before becoming healthy."
      return 1
    fi

    sleep 2
    ((elapsed+=2))
  done

  fail "$container did not become healthy within ${timeout}s."
}

show_failure_logs() {
  local container="$1"
  printf '\n%s\n' "${YELLOW}Recent logs for $container:${RESET}"
  "$DOCKER" logs --tail 80 "$container" 2>&1 || true
}

start_existing_or_compose() {
  local slug="$1"
  local db world

  db="$(database_container "$slug")"
  world="$(world_container "$slug")"

  if container_exists "$db" && container_exists "$world"; then
    if ! container_running "$db"; then
      printf '%s\n' "${CYAN}Starting ${REALM_NAMES[$slug]} database...${RESET}"
      "$DOCKER" start "$db" >/dev/null || return 1
    fi

    if ! wait_for_healthy "$db"; then
      show_failure_logs "$db"
      return 1
    fi

    if ! container_running "$world"; then
      printf '%s\n' "${CYAN}Starting ${REALM_NAMES[$slug]} worldserver...${RESET}"
      "$DOCKER" start "$world" >/dev/null || return 1
    fi
  else
    printf '%s\n' "${CYAN}Creating/starting ${REALM_NAMES[$slug]} runtime...${RESET}"
    realm_compose "$slug" up -d --no-build worldserver || return 1
  fi

  if ! wait_for_running "$world" 90; then
    show_failure_logs "$world"
    return 1
  fi
}

start_shared_services() {
  local db="$VANILLA_DB"
  local auth="$VANILLA_AUTH"

  if ! container_exists "$db"; then
    printf '%s\n' "${CYAN}Creating shared Vanilla database...${RESET}"
    realm_compose "vanilla-wotlk" up -d --no-build database || return 1
  elif ! container_running "$db"; then
    printf '%s\n' "${CYAN}Starting shared Vanilla database...${RESET}"
    "$DOCKER" start "$db" >/dev/null || return 1
  fi

  if ! wait_for_healthy "$db"; then
    show_failure_logs "$db"
    return 1
  fi

  if ! container_exists "$auth"; then
    printf '%s\n' "${CYAN}Creating shared Vanilla authserver...${RESET}"
    realm_compose "vanilla-wotlk" up -d --no-build authserver || return 1
  elif ! container_running "$auth"; then
    printf '%s\n' "${CYAN}Starting shared Vanilla authserver...${RESET}"
    "$DOCKER" start "$auth" >/dev/null || return 1
  fi

  if ! wait_for_running "$auth" 60; then
    show_failure_logs "$auth"
    return 1
  fi
}

start_realm() {
  local slug="$1"

  check_prerequisites || return 1
  start_shared_services || return 1
  start_existing_or_compose "$slug" || return 1

  printf '%s\n' "${GREEN}${REALM_NAMES[$slug]} is online on port ${REALM_PORTS[$slug]}.${RESET}"
}

any_derived_world_running() {
  local slug world

  for slug in "faction-free" "wargoblin" "arac" "ultimate"; do
    world="$(world_container "$slug")"
    if container_running "$world"; then
      return 0
    fi
  done

  return 1
}

stop_container_if_running() {
  local container="$1"

  if container_running "$container"; then
    "$DOCKER" stop "$container" >/dev/null
  fi
}

stop_realm() {
  local slug="$1"
  local db world

  check_prerequisites || return 1

  db="$(database_container "$slug")"
  world="$(world_container "$slug")"

  printf '%s\n' "${CYAN}Stopping ${REALM_NAMES[$slug]}...${RESET}"
  stop_container_if_running "$world"

  if [[ "$slug" == "vanilla-wotlk" ]]; then
    if any_derived_world_running; then
      printf '%s\n' "${YELLOW}Shared Vanilla database/authserver remain online because another realm is running.${RESET}"
    else
      stop_container_if_running "$VANILLA_AUTH"
      stop_container_if_running "$VANILLA_DB"
    fi
  else
    stop_container_if_running "$db"
  fi

  printf '%s\n' "${GREEN}${REALM_NAMES[$slug]} is stopped.${RESET}"
}

restart_realm() {
  local slug="$1"

  stop_realm "$slug" || return 1
  start_realm "$slug"
}

start_all() {
  local slug

  check_prerequisites || return 1
  start_shared_services || return 1

  for slug in "${REALM_SLUGS[@]}"; do
    start_existing_or_compose "$slug" || return 1
  done

  printf '%s\n' "${GREEN}All five realms are online.${RESET}"
}

stop_all() {
  local slug db world

  check_prerequisites || return 1
  printf '%s\n' "${CYAN}Stopping all five realms...${RESET}"

  for slug in "ultimate" "arac" "wargoblin" "faction-free" "vanilla-wotlk"; do
    world="$(world_container "$slug")"
    stop_container_if_running "$world"
  done

  for slug in "ultimate" "arac" "wargoblin" "faction-free"; do
    db="$(database_container "$slug")"
    stop_container_if_running "$db"
  done

  stop_container_if_running "$VANILLA_AUTH"
  stop_container_if_running "$VANILLA_DB"

  printf '%s\n' "${GREEN}All five realms and shared services are stopped.${RESET}"
}

status_detail() {
  local container="$1"
  local state health

  state="$(container_state "$container")"
  health="$(container_health "$container")"

  if [[ "$state" == "running" ]]; then
    if [[ "$health" == "healthy" || "$health" == "none" ]]; then
      printf '%b' "${GREEN}${state}${RESET}"
    else
      printf '%b' "${YELLOW}${state}; health=${health}${RESET}"
    fi
  elif [[ "$state" == "exited" || "$state" == "created" ]]; then
    printf '%b' "${YELLOW}${state}${RESET}"
  else
    printf '%b' "${RED}${state}${RESET}"
  fi
}

show_status() {
  local slug db world

  check_prerequisites || return 1

  printf '%s\n' "${BOLD}Shared infrastructure${RESET}"
  printf '  %-26s %b\n' "Vanilla database" "$(status_detail "$VANILLA_DB")"
  printf '  %-26s %b\n' "Authentication server" "$(status_detail "$VANILLA_AUTH")"

  printf '\n%s\n' "${BOLD}Realms${RESET}"
  printf '  %-16s %-8s %-20s %-20s %s\n' \
    "Realm" "Port" "Database" "Worldserver" "Role"

  for slug in "${REALM_SLUGS[@]}"; do
    db="$(database_container "$slug")"
    world="$(world_container "$slug")"

    printf '  %-16s %-8s %-20b %-20b %s\n' \
      "${REALM_NAMES[$slug]}" \
      "${REALM_PORTS[$slug]}" \
      "$(status_detail "$db")" \
      "$(status_detail "$world")" \
      "${REALM_NOTES[$slug]}"
  done

  printf '\n%s\n' "${BOLD}Published local ports${RESET}"
  "$DOCKER" ps --format '  {{.Names}}  {{.Ports}}' |
    grep -E 'blaine-ac-(vanilla-wotlk|faction-free|wargoblin|arac|ultimate)-(authserver|worldserver)' ||
    printf '%s\n' "  none"
}

select_realm() {
  local index=1 slug choice

  printf '%s\n' "Select realm:"
  for slug in "${REALM_SLUGS[@]}"; do
    printf '  %d) %s (ID %s, port %s)\n' \
      "$index" \
      "${REALM_NAMES[$slug]}" \
      "${REALM_IDS[$slug]}" \
      "${REALM_PORTS[$slug]}"
    ((index++))
  done

  printf '%s' "Selection: "
  read -r choice

  case "$choice" in
    1) SELECTED_SLUG="vanilla-wotlk" ;;
    2) SELECTED_SLUG="faction-free" ;;
    3) SELECTED_SLUG="wargoblin" ;;
    4) SELECTED_SLUG="arac" ;;
    5) SELECTED_SLUG="ultimate" ;;
    *)
      printf '%s\n' "${YELLOW}Invalid realm selection.${RESET}"
      return 1
      ;;
  esac
}

show_logs() {
  local choice container

  check_prerequisites || return 1

  printf '%s\n' "Log target:"
  printf '%s\n' "  1) Realm worldserver"
  printf '%s\n' "  2) Realm database"
  printf '%s\n' "  3) Shared authentication server"
  printf '%s' "Selection: "
  read -r choice

  case "$choice" in
    1)
      select_realm || return 1
      container="$(world_container "$SELECTED_SLUG")"
      ;;
    2)
      select_realm || return 1
      container="$(database_container "$SELECTED_SLUG")"
      ;;
    3)
      container="$VANILLA_AUTH"
      ;;
    *)
      printf '%s\n' "${YELLOW}Invalid log selection.${RESET}"
      return 1
      ;;
  esac

  printf '\n%s\n' "${BOLD}Recent logs: $container${RESET}"
  "$DOCKER" logs --tail 120 "$container" 2>&1 ||
    printf '%s\n' "${RED}Container is missing or logs are unavailable.${RESET}"
}

main_menu() {
  local action

  while true; do
    header
    show_status 2>/dev/null || true

    printf '\n%s\n' "${BOLD}Actions${RESET}"
    printf '%s\n' "  1) Start all five realms"
    printf '%s\n' "  2) Stop all five realms"
    printf '%s\n' "  3) Start one realm"
    printf '%s\n' "  4) Stop one realm"
    printf '%s\n' "  5) Restart one realm"
    printf '%s\n' "  6) View recent logs"
    printf '%s\n' "  7) Refresh status"
    printf '%s\n' "  0) Exit"
    printf '\n%s' "Select: "
    read -r action

    printf '\n'
    case "$action" in
      1) start_all; pause ;;
      2) stop_all; pause ;;
      3) select_realm && start_realm "$SELECTED_SLUG"; pause ;;
      4) select_realm && stop_realm "$SELECTED_SLUG"; pause ;;
      5) select_realm && restart_realm "$SELECTED_SLUG"; pause ;;
      6) show_logs; pause ;;
      7) ;;
      0) exit 0 ;;
      *) printf '%s\n' "${YELLOW}Invalid selection.${RESET}"; pause ;;
    esac
  done
}

case "${1:-}" in
  --status)
    show_status
    ;;
  --version)
    printf '%s\n' "blAIne Realm Control $VERSION"
    ;;
  "")
    main_menu
    ;;
  *)
    printf '%s\n' "Usage: blaine-realm-control [--status|--version]" >&2
    exit 2
    ;;
esac
CONTROL_SCRIPT

chmod 700 "$PROJECT_CONTROL"

rm -f "$LOCAL_CONTROL"
ln -s "$PROJECT_CONTROL" "$LOCAL_CONTROL"

cat > "$DESKTOP_FILE" <<DESKTOP
[Desktop Entry]
Type=Application
Name=blAIne Realm Control
Comment=Manage all five local AzerothCore realms
Exec=konsole -e $LOCAL_CONTROL
Icon=utilities-terminal
Terminal=false
Categories=Game;Utility;
StartupNotify=true
DESKTOP

chmod 700 "$DESKTOP_FILE"

bash -n "$PROJECT_CONTROL"

"$PROJECT_CONTROL" --version

echo
echo "INSTALL: PASS"
echo "Project executable:"
echo "  $PROJECT_CONTROL"
echo "Local launcher:"
echo "  $LOCAL_CONTROL"
echo "Desktop shortcut:"
echo "  $DESKTOP_FILE"
echo "Backup directory:"
echo "  $ROOT/private/backups/realm-control"

```
