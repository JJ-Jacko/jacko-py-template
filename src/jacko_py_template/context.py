from pathlib import Path

from jacko_py_template.other import load_config
from jacko_py_template.dicts import Config


__all__ = [
    # Web
    "BASE_URLS",
    "USER_AGENT",

    # Config
    "CONFIG"
]

# Path
CONFIG_FILE = Path("config.toml")

# Web
class BASE_URLS:
    EXAMPLE = "https://example.com"
    
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36 Edg/151.0.0.0"

# Initialization
CONFIG: Config = load_config(CONFIG_FILE)
