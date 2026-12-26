import asyncio
import time
from concurrent.futures import ThreadPoolExecutor


# asyncio and threading together 
# humlog code ko main thread ki jagah aur kisi thread pe run krnge


def check_stock(item):
    print(f"Cheching {item} stock...");
    time.sleep(3) #Blocking operation
    print(f"{item} stock: 99");


async def main():
    loop = asyncio.get_running_loop();
    with ThreadPoolExecutor() as pool:
        result = await loop.run_in_executor(pool, check_stock, "Jacket");
        print(result);

# run_in_executor runs the blocking code in another thread (Not in main thread)


asyncio.run(main());
