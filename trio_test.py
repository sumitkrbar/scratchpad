import trio

async def worker(name, delay):
    print(f"{name} started")
    await trio.sleep(delay)
    print(f"{name} finished")

async def worker2(name):
    try:
        while True:
            print(f"{name} working")
            await trio.sleep(1)
    except trio.Cancelled:
        print(f"{name} got cancelled")

async def good_task():
    try:
        while True:
            print("Good task running")
            await trio.sleep(1)
    except trio.Cancelled:
        print("Good task cancelled")

async def bad_task():
    await trio.sleep(2)
    raise ValueError("Boom")

async def main():
    async with trio.open_nursery() as nursery:
        
        # nursery.start_soon(worker, "A", 2)
        # nursery.start_soon(worker, "B", 4)
        # nursery.start_soon(worker, "C", 6)

        # nursery.start_soon(worker2, "A")
        # nursery.start_soon(worker2, "B")

        # await trio.sleep(3)
        # nursery.cancel_scope.cancel()

        nursery.start_soon(good_task)
        nursery.start_soon(bad_task)

trio.run(main)