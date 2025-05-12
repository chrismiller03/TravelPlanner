#!/usr/bin/env bash
set -euo pipefail
python -m trailmapper.cli export --trip data/sample.json --out itinerary.txt
echo "itinerary written to itinerary.txt"

