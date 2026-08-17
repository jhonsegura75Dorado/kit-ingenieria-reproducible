import os
from dataclasses import dataclass
from enum import StrEnum


class Environment(StrEnum):
    DEVELOPMENT = "development"
    TEST = "test"
    PRODUCTION = "production"


class LogLevel(StrEnum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


@dataclass(frozen=True, slots=True)
class Settings:
    environment: Environment
    log_level: LogLevel


def load_settings() -> Settings:
    """Load and validate application settings from environment variables."""

    environment_value = os.getenv("APP_ENV", "development").lower()
    log_level_value = os.getenv("LOG_LEVEL", "INFO").upper()

    try:
        environment = Environment(environment_value)
    except ValueError as error:
        raise ValueError(f"Unsupported APP_ENV: {environment_value}") from error

    try:
        log_level = LogLevel(log_level_value)
    except ValueError as error:
        raise ValueError(f"Unsupported LOG_LEVEL: {log_level_value}") from error

    return Settings(environment=environment, log_level=log_level)
