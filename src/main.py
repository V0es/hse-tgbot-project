import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from handlers import food, profile, progress, water, workout
from src.config import get_settings


async def main() -> None:
    settings = get_settings()
    if not settings.bot.token:
        raise AttributeError("No bot token")
    bot = Bot(
        token=settings.bot.token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    dp = Dispatcher()

    dp.include_router(profile.router)
    dp.include_router(food.router)
    dp.include_router(progress.router)
    dp.include_router(water.router)
    dp.include_router(workout.router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
