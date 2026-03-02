import trio

async def worker(name, delay):
    print(f"{name} started")
    await trio.sleep(delay)
    print(f"{name} finished")

async def main():
    async with trio.open_nursery() as nursery:
        nursery.start_soon(worker, "A", 2)
        nursery.start_soon(worker, "B", 4)
        nursery.start_soon(worker, "C", 6)

trio.run(main)