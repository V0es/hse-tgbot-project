from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from config import WORKOUTS
from users import user_repo

router = Router()


@router.message(Command("log_workout"))
async def process_workout(message: Message) -> None:
    if not message.text:
        await message.answer("Введите вид и длительность тренировки в минутах!")
        return
    cmd = message.text.split(maxsplit=1)[1]
    train_type, duration = cmd.rsplit(maxsplit=1)

    user_id = message.from_user.id if message.from_user else 0

    workout_water = (int(duration) // 30) * 200

    burnage = WORKOUTS.get(train_type)
    if not burnage:
        await message.answer("Такой тренировки нет в базе, считаем как 7 ккал/мин")
        burnage = 7

    await message.answer(
        f"{train_type} {duration} минут — {burnage * int(duration)} ккал. Дополнительно: выпейте {workout_water} мл воды."
    )
    user_repo.update_daily_water(user_id, workout_water)
    user_repo.update_calories_burned(user_id, burnage * int(duration))
