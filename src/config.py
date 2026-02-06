from functools import lru_cache

from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

WORKOUTS = {"бег": 10, "отжимания": 5, "подтягивания": 7, "плавание": 11, "теннис": 8}
FOODS = {"банан": 89, "шоколад": 200, "хлеб": 150}


class BotSettings(BaseModel):
    token: str | None = None


class Settings(BaseSettings):
    bot: BotSettings = Field(default_factory=BotSettings)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
