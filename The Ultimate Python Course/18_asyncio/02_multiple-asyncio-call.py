import asyncio;
import time;


async def brew_chai(name):
    print(f"{name} is brewing...");
    # time.sleep(3);  # blocks the main thread and wait
    await asyncio.sleep(3);  # wait for completion but doesn't block the main thread
    print(f"{name} DONE");


async def main():
    await asyncio.gather(
        brew_chai("Masala Chai"),
        brew_chai("Ginger Chai"),
        brew_chai("Lemaon tea"),
    )


start = time.time();
asyncio.run(main());
end = time.time();

print(f"**Total time taken**: {end - start}");

# time.sleep(3)  9sec
# await asyncio.sleep(3)  3sec
# (if we use time.sleep() instead of asyncio.sleep() it takes more time because it blocks the main thread)
