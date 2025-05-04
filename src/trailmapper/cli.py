import argparse
from pathlib import Path
from .models import Trip, Segment, PackingItem
from .io import load_trip, save_trip, export_itinerary


def cmd_new(args: argparse.Namespace) -> None:
    trip = Trip(title=args.title, start=args.start, end=args.end, notes=args.notes or "")
    save_trip(trip, args.trip)
    print(f"created {args.trip}")


def cmd_add_segment(args: argparse.Namespace) -> None:
    trip = load_trip(args.trip)
    trip.segments.append(
        Segment(origin=args.origin, destination=args.destination, distance_km=args.distance, elevation_m=args.elev)
    )
    save_trip(trip, args.trip)
    print("segment added")


def cmd_add_item(args: argparse.Namespace) -> None:
    trip = load_trip(args.trip)
    item = PackingItem(name=args.name, quantity=args.qty, cost=args.cost)
    trip.packing.append(item)
    trip.budget.items.append(item)
    save_trip(trip, args.trip)
    print("item added")


def cmd_budget(args: argparse.Namespace) -> None:
    trip = load_trip(args.trip)
    # round to two decimals for cleaner output
    print(f"Total: {trip.budget.total():.2f} {trip.budget.currency}")


def cmd_export(args: argparse.Namespace) -> None:
    trip = load_trip(args.trip)
    txt = export_itinerary(trip)
    out = Path(args.out)
    out.write_text(txt, encoding="utf-8")
    print(f"written {out}")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="trailmapper")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("new", help="create new trip json")
    sp.add_argument("--title", required=True)
    sp.add_argument("--start", required=True)
    sp.add_argument("--end", required=True)
    sp.add_argument("--notes")
    sp.add_argument("--trip", required=True)
    sp.set_defaults(func=cmd_new)

    sp = sub.add_parser("add-segment", help="append a route segment")
    sp.add_argument("--trip", required=True)
    sp.add_argument("--origin", required=True)
    sp.add_argument("--destination", required=True)
    sp.add_argument("--distance", type=float, required=True)
    sp.add_argument("--elev", type=float, default=0.0)
    sp.set_defaults(func=cmd_add_segment)

    sp = sub.add_parser("add-item", help="append a packing/budget item")
    sp.add_argument("--trip", required=True)
    sp.add_argument("--name", required=True)
    sp.add_argument("--qty", type=int, default=1)
    sp.add_argument("--cost", type=float, default=0.0)
    sp.set_defaults(func=cmd_add_item)

    sp = sub.add_parser("budget", help="show total budget")
    sp.add_argument("--trip", required=True)
    sp.set_defaults(func=cmd_budget)

    sp = sub.add_parser("export", help="write itinerary text file")
    sp.add_argument("--trip", required=True)
    sp.add_argument("--out", required=True)
    sp.set_defaults(func=cmd_export)

    return p


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
