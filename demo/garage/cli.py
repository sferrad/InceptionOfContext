"""Display helpers."""
from __future__ import annotations

from .models import Car


def format_car(car: Car) -> str:
    tags = ", ".join(car.tags) if car.tags else "-"
    return f"#{car.id} {car.label()} | {car.mileage_km} km | tags: {tags}"


def print_inventory(cars: list[Car]) -> None:
    """Print every car, one per line."""
    if not cars:
        print("Garage vide.")
        return
    for car in cars:
        print(format_car(car))
