from pydantic import BaseModel, Field


class Profile(BaseModel):
    weight: int
    height: int
    age: int
    activity_minutes: int
    location: str


class Goals(BaseModel):
    water: int = 0
    calories: float = 0


class Daily(BaseModel):
    water: int = 0
    calories_eaten: int = 0
    calories_burned: int = 0


class User(BaseModel):
    user_id: int
    profile: Profile
    goals: Goals = Field(default_factory=Goals)
    daily: Daily = Field(default_factory=Daily)


class UserDictRepository:
    def __init__(self) -> None:
        self.users: dict[int, User] = {}

    def get_user_by_id(self, user_id: int) -> User | None:
        user = self.users.get(user_id)
        return user

    def add_user(self, user: User) -> User:
        self.users[user.user_id] = user
        return user

    def update_daily_water(self, user_id: int, value: int) -> User:
        self.users[user_id].daily.water += value

        return self.users[user_id]

    def update_calories_eaten(self, user_id: int, value: int) -> User:
        self.users[user_id].daily.calories_eaten += value

        return self.users[user_id]

    def update_calories_burned(self, user_id: int, value: int) -> User:
        self.users[user_id].daily.calories_burned += value

        return self.users[user_id]

    def update_water_goal(self, user_id: int, value: int) -> User:
        self.users[user_id].goals.water += value

        return self.users[user_id]


user_repo = UserDictRepository()
