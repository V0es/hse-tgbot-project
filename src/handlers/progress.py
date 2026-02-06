from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from src.users import user_repo

router = Router()


@router.message(Command("check_progress"))
async def check_progress(message: Message) -> None:
    user_id = message.from_user.id if message.from_user else 0

    user = user_repo.get_user_by_id(user_id)
    if not user:
        return
    await message.answer(
        "Вода:"
        f"- Выпито: {user.daily.water} мл из {user.goals.water} мл"
        f"- Осталось: {user.goals.water - user.daily.water} мл\n"
        "Калории:"
        f"- Потреблено: {user.daily.calories_eaten} ккал из {user.goals.calories} ккал"
        f"- Сожжено: {user.daily.calories_burned} ккал"
        f"- Баланс: {user.daily.calories_eaten - user.daily.calories_burned} ккал"
    )
