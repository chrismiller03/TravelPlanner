import json
from pathlib import Path
from .models import Trip, Segment, PackingItem, Budget
from .formatting import km, meters


def load_trip(path: str) -> Trip:
    p = Path(path)
    data = json.loads(p.read_text(encoding="utf-8"))
    segments = [Segment(**s) for s in data.get("segments", [])]
    packing = [PackingItem(**x) for x in data.get("packing", [])]
    budget = Budget(**data.get("budget", {}))
    return Trip(
        title=data["title"],
        start=data["start"],
        end=data["end"],
        notes=data.get("notes", ""),
        segments=segments,
        packing=packing,
        budget=budget,
    )


def save_trip(trip: Trip, path: str) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    data = {
        "title": trip.title,
        "start": trip.start,
        "end": trip.end,
        "notes": trip.notes,
        "segments": [
            {
                "origin": s.origin,
                "destination": s.destination,
                "distance_km": s.distance_km,
                "elevation_m": s.elevation_m,
            }
            for s in trip.segments
        ],
        "packing": [
            {"name": i.name, "quantity": i.quantity, "cost": i.cost}
            for i in trip.packing
        ],
        "budget": {"currency": trip.budget.currency, "items": [
            {"name": i.name, "quantity": i.quantity, "cost": i.cost}
            for i in trip.budget.items
        ]},
    }
    p.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def export_itinerary(trip: Trip) -> str:
    lines = [f"Trip: {trip.title}", f"Dates: {trip.start} → {trip.end}"]
    if trip.notes:
        lines.append("")
        lines.append(trip.notes)
    if trip.segments:
        lines.append("")
        lines.append("Segments:")
        for idx, s in enumerate(trip.segments, 1):
            lines.append(
                f"  {idx}. {s.origin} → {s.destination} | {km(s.distance_km)}, Δ {meters(s.elevation_m)}"
            )
    if trip.packing:
        lines.append("")
        lines.append("Packing:")
        for i in trip.packing:
            lines.append(f"  - {i.name} x{i.quantity}")
    lines.append("")
    lines.append(f"Budget total: {trip.budget.total():.2f} {trip.budget.currency}")
    return "\n".join(lines)
