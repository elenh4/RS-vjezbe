import asyncio

Istek = 0.3            
pocetna_odgoda = 0.5   
max = 3

trajanja = {1: 0.8, 2: 0.6, 3: 0.1}


async def dohvati_brzinu(pokusaj):
    await asyncio.sleep(trajanja[pokusaj])
    return 54


async def dohvati_s_ponavljanjem():
    odgoda = pocetna_odgoda
    poslano = 0
    cekanja = 0
    for pokusaj in range(1, max + 1):
        poslano += 1
        try:
            brzina = await asyncio.wait_for(dohvati_brzinu(pokusaj), timeout=Istek)
            print(f"Pokušaj {pokusaj}: uspjeh, {brzina} km/h")
            return brzina, poslano, cekanja
        except asyncio.TimeoutError:
            print(f"Pokušaj {pokusaj}: istek vremena ({Istek} s)")
        if pokusaj < max:
            print(f"  čekam {odgoda} s")
            await asyncio.sleep(odgoda)
            cekanja += 1
            odgoda *= 2
    print("Neuspjeh: iskorišteni su svi pokušaji")
    return None, poslano, cekanja


async def main():
    print("Slučaj 1: treći dohvat traje 0,1 s")
    trajanja[3] = 0.1
    brzina, poslano, cekanja = await dohvati_s_ponavljanjem()
    print(f"Rezultat: {brzina}, zahtjeva: {poslano}, čekanja: {cekanja}\n")

    print("Slučaj 2: treći dohvat traje 0,8 s")
    trajanja[3] = 0.8
    brzina, poslano, cekanja = await dohvati_s_ponavljanjem()
    print(f"Rezultat: {brzina}, zahtjeva: {poslano}, čekanja: {cekanja}")


asyncio.run(main())