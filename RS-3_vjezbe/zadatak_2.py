import asyncio

async def dohvat_korisnika():
    await asyncio.sleep(3)
    print("korisnici dohvaćeni")
    return[
        {"id": 1, "ime": "Ana", "email": "ana@gmail.com"},
        {"id": 2, "ime": "Marko", "email": "marko@gmail.com"},
        {"id": 3, "ime": "Ivana", "email": "ivana@gmail.com"},
    ]

async def dohvat_proizvoda():
    await asyncio.sleep(5)
    print("Proizvodi dohvaćeni")
    return [
        {"id": 101, "naziv": "Kruh", "cijena": 2.99},
        {"id": 102, "naziv": "Voda", "cijena": 1.50},
        {"id": 103, "naziv": "šečer", "cijena": 3.00},
    ]

async def main():
    korisnici, proizvodi = await asyncio.gather(
        dohvat_korisnika(),
        dohvat_proizvoda()
    )
    print("Korisnici:", korisnici)
    print("Proizvodi:", proizvodi)

asyncio.run(main())