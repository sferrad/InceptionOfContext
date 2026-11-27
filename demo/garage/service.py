"""Public API of the garage app."""
from __future__ import annotations

import asyncio

from .models import Car
from .storage import Storage

MIN_YEAR = 1950


class GarageService:
    """Validates input and exposes search helpers on top of Storage."""

    def __init__(self, storage: Storage | None = None) -> None:
        self.storage = storage or Storage()

    def add_car(self, brand: str, model: str, year: int, mileage_km: int = 0,
                tags: list[str] | None = None) -> Car:
        """Add a car after validating its fields."""
        brand = self.normalize(brand)
        if not brand:
            raise ValueError("brand must not be empty")
        if year < MIN_YEAR:
            raise ValueError(f"year must be >= {MIN_YEAR}")
        if mileage_km < 0:
            raise ValueError("mileage must be positive")
        return self.storage.add(brand, model.strip(), year, mileage_km, tags)

    def find(self, car_id: int) -> Car | None:
        return self.storage.get(car_id)

    def search(self, term: str) -> list[Car]:
        """Return cars whose brand or model contains the term."""
        term = (term or "").lower()
        if not term:
            return []
        return [c for c in self.storage.list_all()
                if term in c.brand.lower() or term in c.model.lower()]

    def by_brand(self, brand: str) -> list[Car]:
        brand = self.normalize(brand)
        return [c for c in self.storage.list_all() if c.brand == brand]

    def remove(self, car_id: int) -> bool:
        return self.storage.delete(car_id)

    @staticmethod
    def normalize(text: str) -> str:
        return (text or "").strip().title()


async def estimate_price(car: Car) -> int:
    """Fake async price estimation (simulates a slow external call)."""
    await asyncio.sleep(0.01)
    base = 20000
    return max(1000, base - car.age * 800 - car.mileage_km // 20)
