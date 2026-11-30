from document import DrawingDocument, History
from models import Circle, Point


def test_undo_restores_positions_after_move() -> None:
    document = DrawingDocument()
    document.add(Circle(Point(1, 1), 2))
    history = History(document)

    history.backup()
    document.move_all(10, 10)
    history.undo()

    assert document.shapes()[0].center == Point(1, 1)


def test_undo_removes_added_shape() -> None:
    document = DrawingDocument()
    history = History(document)

    history.backup()
    document.add(Circle(Point(0, 0), 1))
    history.undo()

    assert document.shapes() == ()


def test_undo_without_snapshots_does_nothing() -> None:
    document = DrawingDocument()
    circle = Circle(Point(0, 0), 1)
    document.add(circle)

    History(document).undo()

    assert document.shapes() == (circle,)


def test_undo_walks_back_through_snapshots_in_reverse_order() -> None:
    document = DrawingDocument()
    document.add(Circle(Point(0, 0), 1))
    history = History(document)

    history.backup()
    document.move_all(10, 0)   # 10
    history.backup()
    document.move_all(10, 0)   # 20
    history.backup()
    document.move_all(10, 0)   # 30

    history.undo()
    assert document.shapes()[0].center == Point(20, 0)

    history.undo()
    assert document.shapes()[0].center == Point(10, 0)

    history.undo()
    assert document.shapes()[0].center == Point(0, 0)


def test_undo_after_exhausting_snapshots_keeps_restored_state() -> None:
    document = DrawingDocument()
    document.add(Circle(Point(0, 0), 1))
    history = History(document)

    history.backup()
    document.move_all(5, 5)
    history.undo()
    history.undo()

    assert document.shapes()[0].center == Point(0, 0)


def test_style_change_after_backup_does_not_leak_into_snapshot() -> None:
    document = DrawingDocument()
    circle = Circle(Point(0, 0), 1)
    document.add(circle)
    history = History(document)

    history.backup()
    circle.style.fill = "red"
    history.undo()

    assert document.shapes()[0].style.fill == "transparent"
