import asyncio
from concurrent.futures import ProcessPoolExecutor


def encrypt(text):
    print(f"🔏 {text[::-1]}");
    # we are jusing revesing the string


async def main():
    loop = asyncio.get_running_loop();
    with ProcessPoolExecutor() as pool:
        result = loop.run_in_executor(pool, encrypt, "IntekhabAlam");
        print(result);



if (__name__ == "__main__"):
    asyncio.run(main());

