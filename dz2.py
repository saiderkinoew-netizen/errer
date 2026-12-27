#1
import asyncio
async def countdown(start: int):
    for i in range(start, 0, -1):
        print(i)
        await asyncio.sleep(1)
    print("Ракета запущена!")
async def check_engine():
    await asyncio.sleep(0.5)
    print("Проверка двигателя завершена")
async def check_fuel():
    await asyncio.sleep(0.5)
    print("Проверка топлива завершена")
async def check_navigation():
    await asyncio.sleep(0.5)
    print("Проверка системы навигации завершена")
async def launch_sequence(start: int = 5):
    await check_engine()
    await check_fuel()
    await check_navigation()
    await countdown(start)
asyncio.run(launch_sequence(5))


#2
import asyncio


async def check_product(order_id: int):
    await asyncio.sleep(0.4)
    print(f"Заказ #{order_id}: товар проверен")
async def check_payment(order_id: int):
    await asyncio.sleep(0.4)
    print(f"Заказ #{order_id}: оплата подтверждена")
async def create_delivery(order_id: int):
    await asyncio.sleep(0.4)
    print(f"Заказ #{order_id}: доставка оформлена")
async def process_order(order_id: int):
    await check_product(order_id)
    await check_payment(order_id)
    await create_delivery(order_id)
async def main():
    orders = [101, 102, 103]
    for order_id in orders:
        await process_order(order_id)
asyncio.run(main())


#3
import asyncio
import time
async def prepare_coffee(order_id: int, duration: float):
    await asyncio.sleep(duration)
    return f"Заказ #{order_id}: кофе готов"
async def prepare_tea(order_id: int, duration: float):
    await asyncio.sleep(duration)
    return f"Заказ #{order_id}: чай готов"
async def prepare_dessert(order_id: int, duration: float):
    await asyncio.sleep(duration)
    return f"Заказ #{order_id}: десерт готов"
async def main():
    start_time = time.perf_counter()
    task_coffee = asyncio.create_task(prepare_coffee(1, 2.0))
    task_tea = asyncio.create_task(prepare_tea(1, 1.5))
    task_dessert = asyncio.create_task(prepare_dessert(1, 2.5))
    print("Официант обслуживает других клиентов")
    results = await asyncio.gather(task_coffee, task_tea, task_dessert)
    for res in results:
        print(res)
    elapsed = time.perf_counter() - start_time
    print(f"Общее время выполнения: {elapsed:.2f} сек.")
asyncio.run(main())


#4
import asyncio


async def verify_card(card_number: str, holder: str):
    await asyncio.sleep(0.2)
    is_valid = card_number.endswith(("0", "2", "4", "6", "8"))
    return {
        "card_number": card_number,
        "holder": holder,
        "is_valid": is_valid,
    }


async def main():
    cards = [
        (f"4111 1111 1111 {1000 + i}", f"Holder {i + 1}")
        for i in range(20)
    ]
    results = await asyncio.gather(
        *(verify_card(number, holder) for number, holder in cards)
    )
    valid_cards = [r for r in results if r["is_valid"]]
    invalid_cards = [r for r in results if not r["is_valid"]]
    print("Действительные карты:")
    for card in valid_cards:
        print(f"  {card['card_number']} — {card['holder']}")
    print("Недействительные карты:")
    for card in invalid_cards:
        print(f"  {card['card_number']} — {card['holder']}")
    print(f"Успешно проверено карт: {len(valid_cards)}")
asyncio.run(main())
