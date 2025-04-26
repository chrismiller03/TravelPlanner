from dataclasses import dataclass, field
from typing import List


@dataclass
class Segment:
    origin: str
    destination: str
    distance_km: float
    elevation_m: float = 0.0


@dataclass
class PackingItem:
    name: str
    quantity: int = 1
    cost: float = 0.0


@dataclass
class Budget:
    currency: str = "USD"
    items: List[PackingItem] = field(default_factory=list)

    def total(self) -> float:
        return sum(i.cost for i in self.items)


@dataclass
class Trip:
    title: str
    start: str
    end: str
    notes: str = ""
    segments: List[Segment] = field(default_factory=list)
    packing: List[PackingItem] = field(default_factory=list)
    budget: Budget = field(default_factory=Budget)

    def distance_total(self) -> float:
        return sum(s.distance_km for s in self.segments)

