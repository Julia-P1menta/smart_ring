import asyncio
from bleak import BleakClient

ADDRESS = "30:31:42:37:B6:05"

async def main():
    async with BleakClient(ADDRESS) as client:

        print(f"Conectado: {client.is_connected}\n")

        services = client.services

        for service in services:
            print("=" * 60)
            print(f"SERVICE: {service.uuid}")

            for char in service.characteristics:
                print(f"  CHARACTERISTIC: {char.uuid}")
                print(f"  Properties: {char.properties}")

asyncio.run(main())