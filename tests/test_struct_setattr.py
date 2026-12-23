"""Frozen msgspec structs write their own fields only through msgspec.

``object.__setattr__`` on a struct raises ``TypeError`` on Python 3.11 and 3.12, which
``requires-python`` allows, and works on the 3.13 that CI runs. This finds it on any version.
"""

from __future__ import annotations

import ast
from pathlib import Path

import propstore

PACKAGE = Path(propstore.__file__).parent


def _struct_writes(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    return [
        f"{path.relative_to(PACKAGE)}:{node.lineno}"
        for cls in ast.walk(tree)
        if isinstance(cls, ast.ClassDef)
        and any(
            name in ast.unparse(base)
            for base in cls.bases
            for name in ("Struct", "CharterDoc")
        )
        for node in ast.walk(cls)
        if isinstance(node, ast.Attribute) and ast.unparse(node) == "object.__setattr__"
    ]


def test_no_struct_uses_object_setattr() -> None:
    assert [w for path in PACKAGE.rglob("*.py") for w in _struct_writes(path)] == []
