import asyncio


async def secure_data(podaci):
    await asyncio.sleep(3)
    return {
        'prezime': podaci['prezime'],
        'broj_kartice': hash(podaci['broj_kartice']),
        'CVV': hash(podaci['CVV'])
    }

async def main():
    osjetljivi_podaci = [
        {'prezime': 'Horvat', 'broj_kartice': '411111888899998', 'CVV': '123'},
        {'prezime': 'Ivić', 'broj_kartice': '5500000560001984', 'CVV': '456'},
        {'prezime': 'Babić', 'broj_kartice': '340780000569849', 'CVV': '789'},
    ]
    
    zadaci = [asyncio.create_task(secure_data(p)) for p in osjetljivi_podaci]
    rezultati = await asyncio.gather(*zadaci)

    for rezultat in rezultati:
        print(rezultat)

asyncio.run(main())