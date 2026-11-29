import asyncio

ISTEK = 1


async def dohvati_brzinu(kamera_id):
    if kamera_id == 1:
        await asyncio.sleep(0.2)
        return 48
    if kamera_id == 2:
        await asyncio.sleep(2)
        return 65
    if kamera_id == 3:
        await asyncio.sleep(0.1)
        raise ConnectionError("veza prekinuta")
    if kamera_id == 4:
        await asyncio.sleep(0.4)
        return 52




asyncio.run(main())