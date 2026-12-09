from collections.abc import Iterator
from pathlib import Path
from re import Pattern

from ..dbcore import Database
from ..dbcore.db import Model
from ..util import PathLike

class Library(Database):
    path: bytes | str
    directory: PathLike
    path_formats: list[tuple[str, str]]
    replacements: list[tuple[Pattern[str], str]] | None
    def __init__(
        self,
        path: bytes,
        directory: PathLike = "~/Music",
        path_formats: list[tuple[str, str]] = [],
        replacements: list[str] | None = None,
    ): ...
    def items(self, query: str | None = None) -> Iterator[Item]: ...

class LibModel(Model):
    @property
    def filepath(self) -> Path: ...

class Item(LibModel):
    id: int | None
    path: bytes
    album: str
    disctotal: int

    def __init__(self) -> None: ...
