import asyncio;

async def brew_chai():
    print(f"Chai is brewing...");
    await asyncio.sleep(2);
    print(f"Chai brew Done");


asyncio.run(brew_chai());