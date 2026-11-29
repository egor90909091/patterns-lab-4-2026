from __future__ import annotations

import copy
from typing import Any


class DocumentMemento:
    """Снимок состояния документа. Снаружи его содержимое не используется."""

    def __init__(self, shapes: list[Any]) -> None:
        self._shapes = copy.deepcopy(shapes)


class DrawingDocument:
    def __init__(self) -> None:
        self._shapes: list[Any] = []

    def add(self, shape: Any) -> None:
        self._shapes.append(shape)

    def remove(self, shape: Any) -> None:
        self._shapes.remove(shape)

    def shapes(self) -> tuple[Any, ...]:
        return tuple(self._shapes)

    def move_all(self, dx: float, dy: float) -> None:
        for shape in self._shapes:
            shape.move(dx, dy)

    def save(self) -> DocumentMemento:
        return DocumentMemento(self._shapes)

    def restore(self, memento: DocumentMemento) -> None:
        self._shapes = copy.deepcopy(memento._shapes)


class History:
    """Хранит снимки документа и умеет отменять последнее изменение."""

    def __init__(self, document: DrawingDocument) -> None:
        self._document = document
        self._snapshots: list[DocumentMemento] = []

    def backup(self) -> None:
        self._snapshots.append(self._document.save())

    def undo(self) -> None:
        if not self._snapshots:
            return
        self._document.restore(self._snapshots.pop())
