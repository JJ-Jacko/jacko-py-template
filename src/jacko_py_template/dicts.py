from typing import TypedDict


class Project(TypedDict):
    organization: str
    name: str


class Config(TypedDict):
    project: Project
