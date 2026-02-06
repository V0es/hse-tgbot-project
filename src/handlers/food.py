from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from src.states import FoodLogging
from src.users import user_repo

router = Router()


@router.message(Command("log_food"))
async def process_foodname(message: Message, state: FSMContext) -> None:
    if not message.text:
        await message.answer("Введите продукт!")
        return
    await state.set_state(FoodLogging.name)
    food_name = message.text.split(maxsplit=1)[1]
    await state.update_data(food_name=food_name)

    # TODO: get calorage
    calorage = ...

    await state.update_data(calorage=calorage)

    await message.answer(
        f"{food_name} - {calorage} ккал на 100 г. Сколько грамм вы съели?"
    )
    await state.set_state(FoodLogging.amount)


@router.message(FoodLogging.amount)
async def process_food_amount(message: Message, state: FSMContext) -> None:
    if not message.text:
        await message.answer("Введите количество продукта!")
        return
    user_id = message.from_user.id if message.from_user else 0

    food_amount = int(message.text)

    user_repo.update_calories_eaten(user_id, food_amount)

    calorage = await state.get_value("calorage")

    await state.clear()

    if not calorage:
        await message.answer("Не найдена калорийность!")
        return

    await message.answer(f"Записано: {calorage / 100 * food_amount}")
