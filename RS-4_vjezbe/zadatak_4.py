import asyncio
import time

aktivni = 0
najvise_aktivnih = 0


async def obradi_zahtjev(broj_zahtjeva, semafor):
    global aktivni, najvise_aktivnih
    async with semafor:                      
        aktivni += 1
        najvise_aktivnih = max(najvise_aktivnih, aktivni)
        print(f"  Zahtjev {broj_zahtjeva} u obradi (aktivnih: {aktivni})")
        await asyncio.sleep(1)               
        aktivni -= 1


async def pokreni(ogranicenje):
    global aktivni, najvise_aktivnih
    aktivni = najvise_aktivnih = 0
    semafor = asyncio.Semaphore(ogranicenje)
    print(f"Ograničenje: {ogranicenje}")
    pocetak = time.perf_counter()
    await asyncio.gather(*(obradi_zahtjev(i, semafor) for i in range(1, 9)))
    trajanje = time.perf_counter() - pocetak
    print(f"Najveći broj aktivnih zahtjeva: {najvise_aktivnih}")
    print(f"Ukupno trajanje: {trajanje:.2f} s\n")


async def main():
    await pokreni(3)
    await pokreni(4)


asyncio.run(main())