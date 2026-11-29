import asyncio
import time


async def posalji_zahtjev(kamera_id, trajanje):
    print(f"  Kamera {kamera_id}: zahtjev poslan")
    await asyncio.sleep(trajanje)
    print(f"  Kamera {kamera_id}: odgovor zaprimlen")
    return kamera_id


async def main():
    zahtjevi = [(1, 3), (2, 1), (3, 2)]

    

asyncio.run(main())