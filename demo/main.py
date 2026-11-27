"""Entry point of the garage demo."""
import asyncio

from garage import GarageService
from garage.cli import print_inventory
from garage.service import estimate_price


def seed(service: GarageService) -> None:
    service.add_car("citroen", "Xsara", 2001, 180000, ["essence"])
    service.add_car("peugeot", "208", 2019, 45000, ["citadine"])
    service.add_car("renault", "Clio", 2015, 98000)


async def main() -> None:
    service = GarageService()
    seed(service)
    print_inventory(service.storage.list_all())
    first = service.find(1)
    if first:
        price = await estimate_price(first)
        print(f"Prix estimé de {first.label()} : {price} EUR")


if __name__ == "__main__":
    asyncio.run(main())
