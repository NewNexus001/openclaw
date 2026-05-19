"""Entry point for the local personal assistant."""

from pathlib import Path

import yaml


def load_config(config_path: Path | None = None) -> dict:
    """Load configuration from config.yaml."""
    path = config_path or Path(__file__).parent / "config.yaml"
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def main() -> None:
    config = load_config()
    print("Personal assistant ready.")
    print(f"Loaded config keys: {', '.join(config.keys()) or '(none)'}")


if __name__ == "__main__":
    main()
