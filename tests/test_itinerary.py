from src.trailmapper.io import export_itinerary
from src.trailmapper.models import Trip, Segment


def test_export_contains_km_and_m():
    t = Trip(title="x", start="a", end="b")
    t.segments.append(Segment("o","d", 10.0, 123))
    txt = export_itinerary(t)
    assert "10.0 km" in txt and "123 m" in txt

