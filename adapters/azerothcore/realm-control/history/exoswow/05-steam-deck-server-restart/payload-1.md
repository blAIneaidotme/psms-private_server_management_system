# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### Historical creation or patch payload 1

Raw node `e693811a-542a-44ab-8930-918ff2b1257a`, 10337 characters before path sanitization. Original script literal. Not a runnable current release.

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

INSTALL_DIR="${HOME}/.local/bin"
CONTROL="${INSTALL_DIR}/blaine-realm-control"
DESKTOP_DIR="${HOME}/Desktop"
DESKTOP_FILE="${DESKTOP_DIR}/blAIne Realm Control.desktop"

mkdir -p "$INSTALL_DIR" "$DESKTOP_DIR"

cat > "$CONTROL" <<'CONTROL_SCRIPT'
#!/usr/bin/env bash
set -uo pipefail

DOCKER="[local-home-path]"
ROOT="[local-project-path]"
VANILLA_DIR="$ROOT/linux/containers/vanilla-wotlk"
FACTION_DIR="$ROOT/linux/containers/faction-free"

VANILLA_DB="blaine-ac-vanilla-wotlk-database"
VANILLA_AUTH="blaine-ac-vanilla-wotlk-authserver"
VANILLA_WORLD="blaine-ac-vanilla-wotlk-worldserver"
FACTION_DB="blaine-ac-faction-free-database"
FACTION_WORLD="blaine-ac-faction-free-worldserver"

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
    printf '%s\n\n' "AzerothCore local realm manager"
}

fail() {
    printf '%s\n' "${RED}ERROR:${RESET} $*" >&2
    return 1
}

check_prerequisites() {
    [[ -x "$DOCKER" ]] || fail "Docker wrapper not found at $DOCKER"
    [[ -d "$ROOT" ]] || fail "Project drive is not mounted at $ROOT"
    [[ -f "$VANILLA_DIR/compose.yaml" && -f "$VANILLA_DIR/.env" ]] ||
        fail "Vanilla Compose definition is incomplete."
    [[ -f "$FACTION_DIR/compose.yaml" && -f "$FACTION_DIR/.env" ]] ||
        fail "Faction Free Compose definition is incomplete."
    "$DOCKER" info >/dev/null 2>&1 || fail "Docker is not running or is unavailable."
}

vanilla_compose() {
    (
        cd "$VANILLA_DIR" &&
        "$DOCKER" compose --env-file .env -f compose.yaml "$@"
    )
}

faction_compose() {
    (
        cd "$FACTION_DIR" &&
        "$DOCKER" compose --env-file .env -f compose.yaml "$@"
    )
}

container_running() {
    [[ "$("$DOCKER" inspect -f '{{.State.Running}}' "$1" 2>/dev/null || true)" == "true" ]]
}

container_state() {
    "$DOCKER" inspect -f '{{.State.Status}}' "$1" 2>/dev/null || printf 'missing'
}

container_health() {
    "$DOCKER" inspect -f '{{if .State.Health}}{{.State.Health.Status}}{{else}}none{{end}}' "$1" 2>/dev/null || printf 'missing'
}

wait_for_running() {
    local container="$1"
    local timeout="${2:-45}"
    local elapsed=0

    while (( elapsed < timeout )); do
        if container_running "$container"; then
            return 0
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

        if [[ "$state" == "running" && "$health" == "healthy" ]]; then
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
    "$DOCKER" logs --tail 60 "$container" 2>&1 || true
}

start_shared_services() {
    printf '%s\n' "${CYAN}Starting shared database...${RESET}"
    vanilla_compose start database >/dev/null ||
        vanilla_compose up -d --no-deps database
    if ! wait_for_healthy "$VANILLA_DB"; then
        show_failure_logs "$VANILLA_DB"
        return 1
    fi

    printf '%s\n' "${CYAN}Starting shared authentication server...${RESET}"
    vanilla_compose start authserver >/dev/null ||
        vanilla_compose up -d --no-deps authserver
    if ! wait_for_running "$VANILLA_AUTH"; then
        show_failure_logs "$VANILLA_AUTH"
        return 1
    fi
}

start_vanilla() {
    check_prerequisites || return 1
    start_shared_services || return 1

    printf '%s\n' "${CYAN}Starting Vanilla WotLK worldserver...${RESET}"
    vanilla_compose start worldserver >/dev/null ||
        vanilla_compose up -d --no-deps worldserver
    if ! wait_for_running "$VANILLA_WORLD"; then
        show_failure_logs "$VANILLA_WORLD"
        return 1
    fi

    printf '%s\n' "${GREEN}Vanilla WotLK is online.${RESET}"
}

start_faction() {
    check_prerequisites || return 1
    start_shared_services || return 1

    printf '%s\n' "${CYAN}Starting Faction Free database...${RESET}"
    faction_compose start realm-database >/dev/null ||
        faction_compose up -d --no-deps realm-database
    if ! wait_for_healthy "$FACTION_DB"; then
        show_failure_logs "$FACTION_DB"
        return 1
    fi

    printf '%s\n' "${CYAN}Starting Faction Free worldserver...${RESET}"
    faction_compose start worldserver >/dev/null ||
        faction_compose up -d --no-deps worldserver
    if ! wait_for_running "$FACTION_WORLD"; then
        show_failure_logs "$FACTION_WORLD"
        return 1
    fi

    printf '%s\n' "${GREEN}Faction Free is online.${RESET}"
}

start_all() {
    check_prerequisites || return 1
    start_vanilla || return 1
    start_faction || return 1
    printf '%s\n' "${GREEN}Both realms are online.${RESET}"
}

stop_faction() {
    check_prerequisites || return 1
    printf '%s\n' "${CYAN}Stopping Faction Free...${RESET}"
    faction_compose stop worldserver realm-database
    printf '%s\n' "${GREEN}Faction Free is stopped.${RESET}"
}

stop_vanilla() {
    check_prerequisites || return 1

    if container_running "$FACTION_WORLD"; then
        fail "Faction Free is still running and depends on Vanilla's shared services. Stop Faction Free or use Stop All."
        return 1
    fi

    printf '%s\n' "${CYAN}Stopping Vanilla WotLK and shared services...${RESET}"
    vanilla_compose stop worldserver authserver database
    printf '%s\n' "${GREEN}Vanilla WotLK and shared services are stopped.${RESET}"
}

stop_all() {
    check_prerequisites || return 1
    printf '%s\n' "${CYAN}Stopping both realms...${RESET}"
    faction_compose stop worldserver realm-database || true
    vanilla_compose stop worldserver authserver database || true
    printf '%s\n' "${GREEN}Both realms are stopped.${RESET}"
}

restart_vanilla() {
    check_prerequisites || return 1
    if container_running "$FACTION_WORLD"; then
        printf '%s\n' "${YELLOW}Faction Free is online; shared services will remain running.${RESET}"
        vanilla_compose stop worldserver
        start_vanilla
    else
        stop_vanilla && start_vanilla
    fi
}

restart_faction() {
    stop_faction && start_faction
}

status_line() {
    local label="$1"
    local container="$2"
    local state health detail

    state="$(container_state "$container")"
    health="$(container_health "$container")"

    if [[ "$state" == "running" ]]; then
        if [[ "$health" == "healthy" || "$health" == "none" ]]; then
            detail="${GREEN}${state}${RESET}"
        else
            detail="${YELLOW}${state}; health=${health}${RESET}"
        fi
    elif [[ "$state" == "exited" ]]; then
        detail="${YELLOW}${state}${RESET}"
    else
        detail="${RED}${state}${RESET}"
    fi

    printf '  %-30s %b\n' "$label" "$detail"
}

show_status() {
    check_prerequisites || return 1
    printf '%s\n' "${BOLD}Shared infrastructure${RESET}"
    status_line "Vanilla database" "$VANILLA_DB"
    status_line "Authentication server" "$VANILLA_AUTH"

    printf '\n%s\n' "${BOLD}Vanilla WotLK${RESET}"
    status_line "Worldserver" "$VANILLA_WORLD"

    printf '\n%s\n' "${BOLD}Faction Free${RESET}"
    status_line "Realm database" "$FACTION_DB"
    status_line "Worldserver" "$FACTION_WORLD"

    printf '\n%s\n' "${BOLD}Published local ports${RESET}"
    "$DOCKER" ps --format '  {{.Names}}  {{.Ports}}' |
        grep -E 'blaine-ac-(vanilla-wotlk|faction-free)-(authserver|worldserver)' || true
}

show_logs() {
    check_prerequisites || return 1
    printf '%s\n' "1) Vanilla WotLK worldserver"
    printf '%s\n' "2) Faction Free worldserver"
    printf '%s\n' "3) Authentication server"
    printf '%s\n' "4) Vanilla database"
    printf '%s\n' "5) Faction Free database"
    printf '%s' "Select: "
    read -r choice

    case "$choice" in
        1) "$DOCKER" logs --tail 120 "$VANILLA_WORLD" 2>&1 ;;
        2) "$DOCKER" logs --tail 120 "$FACTION_WORLD" 2>&1 ;;
        3) "$DOCKER" logs --tail 120 "$VANILLA_AUTH" 2>&1 ;;
        4) "$DOCKER" logs --tail 120 "$VANILLA_DB" 2>&1 ;;
        5) "$DOCKER" logs --tail 120 "$FACTION_DB" 2>&1 ;;
        *) printf '%s\n' "${YELLOW}Invalid selection.${RESET}" ;;
    esac
}

while true; do
    header
    show_status 2>/dev/null || true

    printf '\n%s\n' "${BOLD}Actions${RESET}"
    printf '%s\n' "  1) Start all realms"
    printf '%s\n' "  2) Stop all realms"
    printf '%s\n' "  3) Start Vanilla WotLK"
    printf '%s\n' "  4) Stop Vanilla WotLK"
    printf '%s\n' "  5) Restart Vanilla WotLK"
    printf '%s\n' "  6) Start Faction Free"
    printf '%s\n' "  7) Stop Faction Free"
    printf '%s\n' "  8) Restart Faction Free"
    printf '%s\n' "  9) Refresh status"
    printf '%s\n' " 10) View recent logs"
    printf '%s\n' "  0) Exit"
    printf '\n%s' "Select: "
    read -r action

    printf '\n'
    case "$action" in
        1) start_all; pause ;;
        2) stop_all; pause ;;
        3) start_vanilla; pause ;;
        4) stop_vanilla; pause ;;
        5) restart_vanilla; pause ;;
        6) start_faction; pause ;;
        7) stop_faction; pause ;;
        8) restart_faction; pause ;;
        9) ;;
        10) show_logs; pause ;;
        0) exit 0 ;;
        *) printf '%s\n' "${YELLOW}Invalid selection.${RESET}"; pause ;;
    esac
done
CONTROL_SCRIPT

chmod +x "$CONTROL"

cat > "$DESKTOP_FILE" <<DESKTOP
[Desktop Entry]
Type=Application
Name=blAIne Realm Control
Comment=Start, stop, inspect, and restart local AzerothCore realms
Exec=konsole -e ${CONTROL}
Icon=utilities-terminal
Terminal=false
Categories=Game;Utility;
StartupNotify=true
DESKTOP

chmod +x "$DESKTOP_FILE"

printf '\nInstalled:\n'
printf '  %s\n' "$CONTROL"
printf '  %s\n' "$DESKTOP_FILE"
printf '\nOpen "blAIne Realm Control" from the Desktop.\n'

```
