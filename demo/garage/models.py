"""Data model for the garage app."""
from __future__ import annotations

from dataclasses import dataclass, field

CURRENT_YEAR = 2026


@dataclass
class Car:
    """A car in the inventory."""

    id: int
    brand: str
    model: str
    year: int
    mileage_km: int = 0
    tags: list[str] = field(default_factory=list)

    @property
    def age(self) -> int:
        """Age of the car in years."""
        return CURRENT_YEAR - self.year

    def label(self) -> str:
        return f"{self.brand} {self.model} ({self.year})"
