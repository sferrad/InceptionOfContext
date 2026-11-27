"""In-memory storage for cars."""
from __future__ import annotations

from .models import Car


class Storage:
    """Keeps cars in a dict indexed by id."""

    def __init__(self) -> None:
        self._cars: dict[int, Car] = {}
        self._next_id = 1

    def add(self, brand: str, model: str, year: int, mileage_km: int = 0,
            tags: list[str] | None = None) -> Car:
        car = Car(self._next_id, brand, model, year, mileage_km, tags or [])
        self._cars[car.id] = car
        self._next_id += 1
        return car

    def get(self, car_id: int) -> Car | None:
        return self._cars.get(car_id)

    def list_all(self) -> list[Car]:
        return list(self._cars.values())

    def delete(self, car_id: int) -> bool:
        return self._cars.pop(car_id, None) is not None
