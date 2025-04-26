from src.trailmapper.models import Trip, Segment, PackingItem


def test_distance_sum():
    t = Trip(title="t", start="2025-01-01", end="2025-01-02")
    t.segments.append(Segment("a","b", 3.2, 10))
    t.segments.append(Segment("b","c", 1.8, 0))
    assert abs(t.distance_total() - 5.0) < 1e-9


def test_budget_total():
    t = Trip(title="t", start="2025-01-01", end="2025-01-02")
    t.packing.append(PackingItem("snack", 2, 3.5))
    t.budget.items.append(PackingItem("fuel", 1, 10))
    assert abs(t.budget.total() - 17.0) < 1e-9

