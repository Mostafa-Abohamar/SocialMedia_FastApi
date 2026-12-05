from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_hostname: str
    database_password: str
    database_username: str
    database_port: int
    database_name: str
    secret_key: str
    algorithm: str
    access_token_expire_minutes: int
    testing_database_hostname: str
    testing_database_password: str
    testing_database_username: str
    testing_database_port: int
    testing_database_name: str
    testing_secret_key: str
    testing_algorithm: str
    testing_access_token_expire_minutes: int
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()  # pyright:ignore
