import os
from pathlib import Path
from typing import Any


def to_env_name(key: str) -> str:
    """Turn a properties key into an environment variable name: backendUrl -> BACKEND_URL."""
    env_name = ""
    for char in key:
        if char.isupper():
            env_name += "_"
        env_name += char.upper()
    return env_name


class Config:
    _instance = None
    _dictionary = {}

    def __new__(cls):
        if cls._instance is None:
            config_path = Path(__file__).parents[4] / "resources" / "urls.properties"

            if not config_path.exists():
                raise FileNotFoundError(f"Config path not found: {config_path}")

            with open(config_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()

                    if not line or line.startswith("#"):
                        continue

                    if "=" in line:
                        key, value = line.split("=", 1)
                        cls._dictionary[key.strip()] = value.strip()

            cls._apply_env_overrides()
            cls._instance = super().__new__(cls)

        return cls._instance

    @classmethod
    def _apply_env_overrides(cls) -> None:
        """Replace a value from the file when an environment variable with the matching name is set."""
        for key in cls._dictionary:
            env_value = os.getenv(to_env_name(key))
            if env_value:
                cls._dictionary[key] = env_value

    @staticmethod
    def fetch(key: str, default_value: Any = None) -> Any:
        return Config()._dictionary.get(key, default_value)
