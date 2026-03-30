import json
import os

CONFIG_PATH = os.path.expanduser("~/.clap/config.json")

DEFAULT_CONFIG = {
    "apps": [],
    "voice": "Daniel",
    "greeting": "Welcome back sir. What are we doing today?",
    "threshold": 0.15
}


def load():
    """Load config from ~/.clap/config.json. Returns None if not found."""
    if not os.path.exists(CONFIG_PATH):
        return None
    with open(CONFIG_PATH) as f:
        data = json.load(f)
    return {**DEFAULT_CONFIG, **data}


def save(config):
    """Save config to ~/.clap/config.json."""
    os.makedirs(os.path.dirname(CONFIG_PATH), exist_ok=True)
    with open(CONFIG_PATH, "w") as f:
        json.dump(config, f, indent=2)
