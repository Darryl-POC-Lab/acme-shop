#!/usr/bin/env bash
# Return the demo to its starting state: remove containers and the locally built images, then rebuild.
set -euo pipefail
cd "$(dirname "$0")/.."
docker compose down --rmi local --remove-orphans
docker compose up -d --build
echo "Demo reset and running."
