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


async def obradi_ocitanje(kamera_id):
    """Vraća (kamera_id, brzina ili None, razlog neuspjeha ili None)."""
    try:
        brzina = await asyncio.wait_for(dohvati_brzinu(kamera_id), timeout=ISTEK)
        return kamera_id, brzina, None
    except asyncio.TimeoutError:
        return kamera_id, None, f"istek vremena ({ISTEK} s)"
    except ConnectionError as e:
        return kamera_id, None, f"pogreška veze ({e})"


async def main():
    rezultati = await asyncio.gather(*(obradi_ocitanje(k) for k in (1, 2, 3, 4)))

    brzine = []
    for kamera_id, brzina, razlog in rezultati:
        if razlog is None:
            print(f"Kamera {kamera_id}: {brzina} km/h")
            brzine.append(brzina)
        else:
            print(f"Kamera {kamera_id}: neuspjeh - {razlog}")

    if brzine:
        print(f"\nProsječna brzina: {sum(brzine) / len(brzine):.0f} km/h")
    else:
        print("\nNema uspješnih očitanja, prosjek se ne može izračunati.")


asyncio.run(main())