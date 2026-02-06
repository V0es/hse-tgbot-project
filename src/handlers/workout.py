from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from src.users import user_repo

router = Router()


@router.message(Command("log_workout"))
async def process_workout(message: Message) -> None:
    if not message.text:
        await message.answer("Введите вид и длительность тренировки в минутах!")
        return
    cmd = message.text.split(maxsplit=1)[1]
    train_type, duration = cmd.rsplit(maxsplit=1)

    waters = int(duration) // 30

    user_repo
