import os
from importlib import metadata
from pathlib import Path

from mc_launcher_cli.dicts import Config
from mc_launcher_cli.other import load_config


__all__ = [
    # Config
    "CONFIG",

    "PROJECT_DATA",
]

# Path
CONFIG_FILE = Path("config.toml")
JAVA_PROGRAM_DIRS = frozenset({
    Path("C:\Program Files\Java"),
})

class MC_RESOURCE:
    DIR = Path(os.environ["APPDATA"]) / ".minecraft"

    VERSIONS = DIR / "versions"

# Other
class HELPING_MESSAGE:
    class ROOT:
        DESCRIPTION = "The Minecraft launcher based on CLI"

        class OPTION:
            VERSION = "show program's version number and exit"
            HELP = "show this help message and exit"

    class JAVA:
        DESCRIPTION = "Manage Java runtime"

        class ACTION:
            LIST = "List Java runtime"

    class INSTANCE:
        DESCRIPTION = "Manage Minecraft instances"

        class ACTION:
            LIST = "List Minecraft instances"
            LAUNCH = "Launch a Minecraft instance"
            REMOVE = "Remove a Minecraft instance"
            INSTALL = "Install a Minecraft version"

        class ARGUMENT:
            INSTANCE_ID = "Minecraft instance ID"
            VERSION_ID = "Minecraft version ID"

# Initialization
VERSION = metadata.version("mc-launcher-cli")
CONFIG: Config = load_config(CONFIG_FILE)

class PROJECT_DATA:
    DIR: Path = Path(os.environ["LOCALAPPDATA"]) / CONFIG["project"]["organization"] / CONFIG["project"]["name"]

    LOGS = DIR / "logs"
