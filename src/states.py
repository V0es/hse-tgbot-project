from aiogram.fsm.state import State, StatesGroup


class ProfileSetting(StatesGroup):
    weight = State()
    height = State()
    age = State()
    activity = State()
    location = State()


class FoodLogging(StatesGroup):
    name = State()
    amount = State()
