from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from users import user_repo

router = Router()


@router.message(Command("check_progress"))
async def check_progress(message: Message) -> None:
    user_id = message.from_user.id if message.from_user else 0

    user = user_repo.get_user_by_id(user_id)
    if not user:
        return
    await message.answer(
        "Вода:\n"
        f"\t- Выпито: {user.daily.water} мл из {user.goals.water} мл\n"
        f"\t- Осталось: {user.goals.water - user.daily.water} мл\n\n"
        "Калории:\n"
        f"\t- Потреблено: {user.daily.calories_eaten} ккал из {user.goals.calories} ккал\n"
        f"\t- Сожжено: {user.daily.calories_burned} ккал\n"
        f"\t- Баланс: {user.daily.calories_eaten - user.daily.calories_burned} ккал"
    )
