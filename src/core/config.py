from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    discord_token: str
    owner_userid: int
    guild_id: int


def get_settings() -> Settings:
    return Settings()  # type: ignore  # noqa: PGH003
