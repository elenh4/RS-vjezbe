import asyncio
import random
import aiohttp

URL = "https://catfact.ninja/fact"
Broj_zahtjeva = 8
max = 3
max_pokusaja = 3
istek = 2



asyncio.run(main())