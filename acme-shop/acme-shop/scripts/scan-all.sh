#!/usr/bin/env bash
# Scan each Acme Shop service twice with Black Duck Detect:
#   1. the source folder (package manager scan: pom.xml, package-lock.json, requirements.txt)
#   2. the built container image (Detect's Docker inspector)
# Each service becomes its own project in Black Duck, like a customer portfolio.
#
# Setup:
#   - Copy .env.example to .env and fill in BLACKDUCK_URL and BLACKDUCK_API_TOKEN.
#   - Get Detect from docs.blackduck.com (use the current download steps) and set
#     DETECT_CMD to the command that runs it, for example DETECT_CMD="./detect.sh".
#   - The app must be built first: scripts/up.sh
set -euo pipefail
cd "$(dirname "$0")/.."

if [ -f .env ]; then set -a; . ./.env; set +a; fi
: "${BLACKDUCK_URL:?Set BLACKDUCK_URL in .env}"
: "${BLACKDUCK_API_TOKEN:?Set BLACKDUCK_API_TOKEN in .env}"
: "${DETECT_CMD:?Set DETECT_CMD to the command that runs Detect}"

VERSION="${APP_VERSION:-1.0.0}"
SERVICES="orders-api storefront recommendations"

for svc in $SERVICES; do
  echo "=== Source scan: $svc ==="
  $DETECT_CMD \
    --blackduck.url="$BLACKDUCK_URL" \
    --blackduck.api.token="$BLACKDUCK_API_TOKEN" \
    --detect.project.name="acme-shop-$svc" \
    --detect.project.version.name="$VERSION" \
    --detect.source.path="$PWD/$svc"

  echo "=== Image scan: $svc ==="
  $DETECT_CMD \
    --blackduck.url="$BLACKDUCK_URL" \
    --blackduck.api.token="$BLACKDUCK_API_TOKEN" \
    --detect.project.name="acme-shop-$svc-image" \
    --detect.project.version.name="$VERSION" \
    --detect.tools=DOCKER \
    --detect.docker.image="acme-shop/$svc:$VERSION"
done
