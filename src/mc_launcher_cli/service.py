from dataclasses import fields
from dataclasses import is_dataclass
from typing import List

from tabulate import tabulate

from mc_launcher_cli.context import JAVA_PROGRAM_DIRS, MC_RESOURCE
from mc_launcher_cli.datas import Java, Minecraft
from mc_launcher_cli.dicts import VersionInfo
from mc_launcher_cli.other import load_config, load_json_file


def print_table[T](
        items: List[T],
        column_order: tuple[str, ...] | None = None,
):
    """
    Arguments:
        items: A list of same type dataclass instances with fields.
        column_order: A tuple contains every dataclass field exactly once.
    """
    if not items:
        return

    first = items[0]
    if not is_dataclass(first):
        raise TypeError("parameter `items` need a list of dataclass instances.")

    if any(type(item) is not type(first) for item in items):
        raise TypeError("parameter `items` need a list of same type dataclass instances.")

    field_names = [field.name for field in fields(first)]
    if column_order is None:
        headers = field_names
    else:
        if (any([
            len(column_order) != len(field_names),
            set(column_order) != set(field_names)
        ])):
            raise ValueError("parameter `column_order` must contains every dataclass field exactly once.")
        headers = list(column_order)

    if not headers:
        raise TypeError("parameter `items` need a list of dataclass instances with fields.")

    rows = []
    for item in items:
        row = []
        for header in headers:
            value = getattr(item, header)
            row.append("-" if value is None or value == "" else str(value))
        rows.append(row)
        
    print(tabulate(rows, headers=headers))


def get_javas():
    javas: List[Java] = []
    
    for java_program_dir in JAVA_PROGRAM_DIRS:
        for java_home in java_program_dir.iterdir():
            release_file = java_home / "release"
            java_file = java_home / "bin/java.exe"

            if not release_file.exists():
                continue

            if not all([
                java_file.exists(),
                java_file.is_file()
            ]):
                continue

            release = load_config(release_file)
            implementor = release.get("IMPLEMENTOR")
            java_version = release.get("JAVA_VERSION")
            os_arch = release.get("OS_ARCH")
            
            javas.append(Java(
                HOME=java_home,
                IMPLEMENTOR=implementor,
                VERSION=java_version,
                OS_ARCH=os_arch
            ))

    return javas


def get_minecrafts():
    minecrafts: List[Minecraft] = []

    for sub in MC_RESOURCE.VERSIONS.iterdir():
        if not sub.is_dir():
            continue

        program_file = sub / f"{sub.name}.jar"
        version_file = sub / f"{sub.name}.json"

        if not all([
            program_file.exists(),
            program_file.is_file(),
            version_file.exists(),
            version_file.is_file()
        ]):
            continue

        version_info: VersionInfo = load_json_file(version_file)

        if sub.name != version_info["id"]:
            continue

        minecrafts.append(Minecraft(
            ID=version_info["id"],
            HOME=sub,
            VERSION=version_info["clientVersion"]
        ))

    return minecrafts
