from typing import Any

from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from src.states import ProfileSetting
from src.users import Goals, Profile, User, user_repo

router = Router()


@router.message(Command("set_profile"))
async def profile_setting_init(message: Message, state: FSMContext) -> None:
    await state.set_state(ProfileSetting.weight)
    await message.answer("Введите ваш вес в (в кг):")


@router.message(ProfileSetting.weight)
async def process_weight(message: Message, state: FSMContext) -> None:
    await state.update_data(weight=message.text)
    await message.answer("Введите ваш рост (в см):")
    await state.set_state(ProfileSetting.height)


@router.message(ProfileSetting.height)
async def process_height(message: Message, state: FSMContext) -> None:
    await state.update_data(height=message.text)
    await message.answer("Введите ваш возраст:")
    await state.set_state(ProfileSetting.age)


@router.message(ProfileSetting.age)
async def process_age(message: Message, state: FSMContext) -> None:
    await state.update_data(age=message.text)
    await message.answer("Сколько минут активности у вас в день?")
    await state.set_state(ProfileSetting.activity)


@router.message(ProfileSetting.activity)
async def process_activity(message: Message, state: FSMContext) -> None:
    await state.update_data(activity=message.text)
    await message.answer("В каком городе вы находитесь?")
    await state.set_state(ProfileSetting.location)


@router.message(ProfileSetting.location)
async def process_location(message: Message, state: FSMContext) -> None:
    data = await state.update_data(location=message.text)
    await state.clear()
    save_profile(message, data)

    await message.answer(str(user_repo.get_user_by_id(message.from_user.id)))


def save_profile(message: Message, data: dict[str, Any]) -> None:
    user_profile = Profile(
        weight=data["weight"],
        height=data["height"],
        age=data["age"],
        activity_minutes=data["activity"],
        location=data["location"],
    )
    user_id = message.from_user.id if message.from_user else 0

    activity_water = user_profile.activity_minutes // 30
    # TODO: get weather

    goals = Goals(
        water=user_profile.weight * 30 + 500 * activity_water,
        calories=10 * user_profile.weight
        + 6.25 * user_profile.height
        - 5 * user_profile.age,
    )

    user_repo.add_user(User(user_id=user_id, profile=user_profile, goals=goals))
