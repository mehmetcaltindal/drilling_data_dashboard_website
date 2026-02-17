from pydantic_settings import BaseSettings
from pydantic import ConfigDict


class Settings(BaseSettings):
    model_config = ConfigDict(env_file="app/.env")
    
    db_password: str
    debug: bool
    db_user: str
    database: str
    db_host: str
    port: int
