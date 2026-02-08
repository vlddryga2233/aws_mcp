from typing import Protocol, List, runtime_checkable
from domain.resource import Resource


@runtime_checkable
class Provider(Protocol):
    def __init__(self, session) -> None: ...
    def get(self, name: str) -> Resource | str: ...
    def list(self) -> List[Resource]: ...
    