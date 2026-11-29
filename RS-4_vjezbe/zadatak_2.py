import asyncio
import aiohttp

URL = "https://catfact.ninja/fact"


async def dohvati_cinjenicu(klijent, broj_zahtjeva):
    async with klijent.get(URL) as odgovor:
        odgovor.raise_for_status()
        podaci = await odgovor.json()
    print(f"Primljen odgovor za zahtjev {broj_zahtjeva}")
    return broj_zahtjeva, podaci["fact"], podaci["length"]




asyncio.run(main())