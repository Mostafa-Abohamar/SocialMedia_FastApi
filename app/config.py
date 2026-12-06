from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str | None = None
    database_url_unpooled: str | None = None
    database_hostname: str = "localhost"
    database_password: str = ""
    database_username: str = "postgres"
    database_port: int = 5432
    database_name: str = "fastAPI"
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    testing_database_hostname: str = "localhost"
    testing_database_password: str = ""
    testing_database_username: str = "postgres"
    testing_database_port: int = 5432
    testing_database_name: str = "fastapi_test"
    testing_secret_key: str = "test-only-secret"
    testing_algorithm: str = "HS256"
    testing_access_token_expire_minutes: int = 30
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()  # pyright:ignore
