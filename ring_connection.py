import asyncio
from bleak import BleakClient

ADDRESS = "30:31:42:37:B6:05"
WRITE_UUID = "6e400002-b5a3-f393-e0a9-e50e24dcca9e"
NOTIFY_UUID = "6e400003-b5a3-f393-e0a9-e50e24dcca9e"


async def main():
    print("Tentando conectar...")

    async with BleakClient(ADDRESS, timeout=20.0) as client:

        print(f"Conectado: {client.is_connected}")

        print("\n=== SERVIÇOS ===\n")

        for service in client.services:

            print(f"[SERVICE] {service.uuid}")

            for char in service.characteristics:

                print(f"   ├── {char.uuid}")
                print(f"   │   Properties: {char.properties}")

                if char.descriptors:
                    for desc in char.descriptors:
                        print(f"   │   Descriptor: {desc.uuid}")

                print()

    print("\nDesconectado.")


asyncio.run(main())
