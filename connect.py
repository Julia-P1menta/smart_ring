import asyncio
from bleak import BleakClient

ADDRESS = "30:31:42:37:B6:05"

NOTIFY = "0000fea1-0000-1000-8000-00805f9b34fb"
WRITE  = "0000fea2-0000-1000-8000-00805f9b34fb"

def callback(sender, data):
    print("RX:", data.hex(" "))

async def main():

    async with BleakClient(ADDRESS) as client:

        print("Conectado:", client.is_connected)

        await client.start_notify(NOTIFY, callback)

        # 🔥 ESSENCIAL (handshake)
        await client.write_gatt_char(WRITE, b"\x01\x00")

        print("Escutando dados...")

        await asyncio.sleep(60)

        await client.stop_notify(NOTIFY)

asyncio.run(main())