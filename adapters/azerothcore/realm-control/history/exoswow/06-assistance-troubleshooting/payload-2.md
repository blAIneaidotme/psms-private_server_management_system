# Historical artifact — do not execute

Archived from the ExosWoW first-pass reconciliation. Local-path placeholders and any additional redactions make this a non-canonical derivative; source and original raw node are linked in provenance.

### Historical creation or patch payload 2

Raw node `1f00adaf-f607-4d77-bbd1-6a356c1b4b42`, 3459 characters before path sanitization. Original script literal. Not a runnable current release.

```bash
#!/usr/bin/env bash
set -Eeuo pipefail
umask 077

usage() {
  cat <<'EOF'
Usage:
  clone-vanilla-realm.sh "Realm Name" slug REALM_ID HOST_PORT

Example:
  clone-vanilla-realm.sh "Example Realm" example-realm 4 8088

Creates, builds, initializes, registers, starts, and validates one new
Vanilla-derived AzerothCore realm. It never uses another derived realm
as a clone source.
EOF
}

die() {
  echo "ERROR: $*" >&2
  exit 1
}

[[ $# -eq 4 ]] || { usage; exit 2; }

REALM_NAME=$1
SLUG=$2
REALM_ID=$3
HOST_PORT=$4

[[ "$REALM_NAME" =~ ^[A-Za-z0-9][A-Za-z0-9._\ -]*$ ]] ||
  die "Realm name may contain letters, numbers, spaces, periods, underscores, and hyphens."

[[ "$SLUG" =~ ^[a-z0-9]+(-[a-z0-9]+)*$ ]] ||
  die "Slug must use lowercase letters, numbers, and single hyphens."

[[ "$REALM_ID" =~ ^[0-9]+$ ]] && (( REALM_ID >= 2 )) ||
  die "Realm ID must be an integer of 2 or greater."

[[ "$HOST_PORT" =~ ^[0-9]+$ ]] &&
  (( HOST_PORT >= 1024 && HOST_PORT <= 65535 )) ||
  die "Host port must be between 1024 and 65535."

ROOT=${AZEROTHCORE_ROOT:-[local-project-path]
DOCKER=${DOCKER_BIN:-[local-home-path]
[[ -x "$DOCKER" ]] || DOCKER=docker
command -v "$DOCKER" >/dev/null 2>&1 || die "Docker command not found."
command -v rsync >/dev/null 2>&1 || die "rsync is required."
command -v python3 >/dev/null 2>&1 || die "python3 is required."
command -v gzip >/dev/null 2>&1 || die "gzip is required."

VAN_SOURCE="$ROOT/repositories/derived/azerothcore-wotlk-vanilla"
VAN_CONTAINERS="$ROOT/linux/containers/vanilla-wotlk"
VAN_RUNTIME="$ROOT/linux/runtime/vanilla-wotlk"

DST_SOURCE="$ROOT/repositories/derived/azerothcore-wotlk-$SLUG"
DST_CONTAINERS="$ROOT/linux/containers/$SLUG"
DST_RUNTIME="$ROOT/linux/runtime/$SLUG"
DST_DATABASES="$ROOT/linux/databases/$SLUG"
DST_BUILDS="$ROOT/linux/builds/$SLUG"
COMPOSE="$DST_CONTAINERS/compose.yaml"
WORLD_CONF="$DST_RUNTIME/etc/worldserver.conf"

VAN_DB_CONTAINER=blaine-ac-vanilla-wotlk-database
DST_DB_CONTAINER="blaine-ac-$SLUG-database"
DST_WORLD_CONTAINER="blaine-ac-$SLUG-worldserver"
SHARED_NETWORK=blaine-ac-vanilla-wotlk-network

BUILD_LOG="$DST_BUILDS/logs/build.log"
IMPORT_LOG="$DST_BUILDS/logs/db-import.log"
START_LOG="$DST_BUILDS/logs/startup.log"
STAMP=$(date +%Y%m%d-%H%M%S)

echo "== Preflight =="

for required in \
  "$VAN_SOURCE" \
  "$VAN_CONTAINERS/compose.yaml" \
  "$VAN_RUNTIME/etc/worldserver.conf"
do
  [[ -e "$required" ]] || die "Missing Vanilla source: $required"
done

"$DOCKER" network inspect "$SHARED_NETWORK" >/dev/null 2>&1 ||
  die "Shared Vanilla auth network is unavailable."

"$DOCKER" inspect "$VAN_DB_CONTAINER" >/dev/null 2>&1 ||
  die "Vanilla database container is unavailable."

for destination in \
  "$DST_SOURCE" \
  "$DST_CONTAINERS" \
  "$DST_RUNTIME" \
  "$DST_DATABASES" \
  "$DST_BUILDS"
do
  [[ ! -e "$destination" ]] ||
    die "Destination already exists: $destination"
done

if "$DOCKER" ps -a --format '{{.Names}}' |
  grep -qxE "blaine-ac-${SLUG}-(database|db-import|client-data-init|worldserver|authserver)"
then
  die "A Docker container already exists for slug $SLUG."
fi

if ss -ltnH 2>/dev/null | awk '{print $4}' | grep -Eq ":${HOST_PORT}$"; then
  die "Host port $HOST_PORT is already listening."
fi

CONFLICTS=$(
  "$DOCKER" exec "$VAN_DB_CONTAINER" \
    sh -lc 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD" -Nse "
      SELECT COUNT(*)
      FROM acore_auth.realmlist
      WHERE id = '"$REALM_ID"'
         OR name = '\
```
