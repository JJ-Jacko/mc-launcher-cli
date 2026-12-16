from typing import TypedDict


class Project(TypedDict):
    organization: str
    name: str


class Config(TypedDict):
    project: Project


class VersionInfo(TypedDict):
    id: str
    type: str
    clientVersion: str
    mainClass: str