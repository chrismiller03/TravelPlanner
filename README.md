# TrailMapper

TrailMapper is a solo side‑project to plan hiking and short travel routes. It focuses on simple, offline‑friendly trip notes, route segments, packing lists, and budget snapshots — without external dependencies or map APIs. The goal is to iterate in tiny steps like a real weekend project.

This repo is intentionally lightweight: just plain Python and JSON files. No build, no runtime setup required.

## Features (work in progress)
- Create trips with title, dates, and notes
- Add segments (origin, destination, distance, elevation)
- Track packing items and cost
- Quick budget summary per trip
- Export a compact text itinerary (uses small formatting helpers)

## Layout
- `src/trailmapper/` core logic
- `data/` example JSON fixtures
- `tests/` minimal unit tests (not executed here)

## Usage (illustrative)
```
python -m trailmapper.cli new --title "Yosemite Weekend"
python -m trailmapper.cli add-segment --trip data/yosemite.json \
  --from "Tunnel View" --to "Glacier Point" --distance 14.2 --elev 890
python -m trailmapper.cli budget --trip data/yosemite.json
```

Tip: keep trips under `data/` and commit them over time to track planning history.

## Notes
This is a personal learning project built incrementally. Commits are small and narrative, reflecting weekend progress.
\n+Roadmap ideas: GPX import, very light map preview via static tiles, CSV export, and CLI autocompletion.
