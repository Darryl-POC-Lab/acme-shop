#!/usr/bin/env bash
# Build and start the whole demo app.
set -euo pipefail
cd "$(dirname "$0")/.."
docker compose up -d --build
echo
echo "Storefront:       http://localhost:8080"
echo "Orders API:       http://localhost:8081/orders"
echo "Recommendations:  http://localhost:8082/recommendations"
