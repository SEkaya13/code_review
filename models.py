from dataclasses import dataclass, field
from typing import Any, Optional #Dict


@dataclass
class User:
    id: int
    name: str
    email: Optional[str] = None
    meta: dict[str, Any] = field(default_factory=dict) #{} ошибка 1-го словаря
