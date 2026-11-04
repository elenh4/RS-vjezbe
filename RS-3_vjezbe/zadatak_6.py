import asyncio, time

async def fetch_data(param):
    print(f"Nešto radim s {param}...")
    await asyncio.sleep(param)
    print(f'Dovršio sam s {param}.')
    return f"Rezultat za {param}"

async def main():
    task1 = asyncio.create_task(fetch_data(1))
    task2 = asyncio.create_task(fetch_data(2))
    result1 = await task1
    print("Fetch 1 uspješno završen.")
    await asyncio.sleep(2) # task2 se u međuvremenu dovršava
    return [result1]


t1 = time.perf_counter()
results = asyncio.run(main())
t2 = time.perf_counter()
print(results)
print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")

# Unutar fetch_data(2) se ispiše tekst da je zaršen, bez await task2, tako da u main() nakon
# await task1 dodamo await asyncio.sleep(2). Time event loop ostaje aktivan dovoljno da
# se task2 izvrši u pozadini prije nego što main() završi i asyncio.run() otkaže sve preostale zadatke.