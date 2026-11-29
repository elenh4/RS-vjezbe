import asyncio
import time


async def posalji_zahtjev(kamera_id, trajanje):
    print(f"  Kamera {kamera_id}: zahtjev poslan")
    await asyncio.sleep(trajanje)
    print(f"  Kamera {kamera_id}: odgovor zaprimlen")
    return kamera_id


async def main():
    zahtjevi = [(1, 3), (2, 1), (3, 2)]

    print("Sekvencijalno:")
    pocetak = time.perf_counter()
    for kamera_id, trajanje in zahtjevi:
        await posalji_zahtjev(kamera_id, trajanje)
    print(f"Ukupno: {time.perf_counter() - pocetak:.2f} \n")

    print("Konkurentno (gather):")
    pocetak = time.perf_counter()
    rezultati = await asyncio.gather(
        *(posalji_zahtjev(k, t) for k, t in zahtjevi)
    )
    print(f"Ukupno: {time.perf_counter() - pocetak:.2f} ")
    print(f"Lista koju vraća gather(): {rezultati}")


asyncio.run(main())