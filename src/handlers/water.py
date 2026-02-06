from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from src.users import user_repo

router = Router()


@router.message(Command("log_water"))
async def process_water(message: Message) -> None:
    if not message.text:
        await message.answer("Введите корректное число!")
        return
    user_id = message.from_user.id if message.from_user else 0
    water_amount = int(message.text.split()[1])

    user = user_repo.update_daily_water(user_id, water_amount)

    await message.answer(
        f"Выпито за день {user.daily.water} мл воды. Осталось до нормы: {user.goals.water - user.daily.water}"
    )
