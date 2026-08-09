"""Datasclasses, sqlmodel, pydantic, etc."""

from typing import Optional

from sqlmodel import SQLModel
from sqlmodel import Field


class Job(SQLModel, table=True):
    __tablename__ = "jobs"

    order: Optional[str] = Field(default=None, primary_key=True)
    name: Optional[str] = Field(default=None)
    address: Optional[str] = Field(default=None)
    