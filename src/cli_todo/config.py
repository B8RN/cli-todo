from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config=SettingsConfigDict(
        env_prefix='TODO_',
        env_file='.env',
        extra='ignore'
    )

    db_path: Path = Path('todo.db')
    log_level: str = 'INFO'

settings = Settings()