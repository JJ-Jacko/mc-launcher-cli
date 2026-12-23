"""Environment operations"""

import ctypes
from typing import List

from mc_launcher_cli.context import PROJECT_DATA
from mc_launcher_cli.context import JAVA_PROGRAM_DIRS
from mc_launcher_cli.context import MC_RESOURCE
from mc_launcher_cli.datas import Java
from mc_launcher_cli.datas import Minecraft
from mc_launcher_cli.dicts import VersionInfo
from mc_launcher_cli.other import load_config
from mc_launcher_cli.other import load_json_file


def run_in_administrator():
    
    match ctypes.windll.shell32.IsUserAnAdmin():
        case 0:
            return False
        case 1:
            return True
        case _:
            raise Exception


def init_project_data():
    PROJECT_DATA.DIR.mkdir(parents=True, exist_ok=True)
    PROJECT_DATA.LOGS.mkdir(parents=True, exist_ok=True)
