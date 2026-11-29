from models import Circle, Point, Rectangle, Style, TextLabel
from visitors import export_to_dict, render_text


def make_shapes():
    return (
        Circle(Point(1, 2), 3, Style(fill="red")),
        Rectangle(Point(0, 0), 4, 5),
        TextLabel(Point(7, 8), "hi", Style(font_family="serif")),
    )


def test_render_text_for_all_shapes() -> None:
    assert render_text(make_shapes()) == (
        "Circle(center=(1, 2), radius=3, fill=red)\n"
        "Rectangle(top_left=(0, 0), size=4x5, fill=transparent)\n"
        "Text(position=(7, 8), text='hi', font=serif)"
    )


def test_export_to_dict_for_all_shapes() -> None:
    assert export_to_dict(make_shapes()) == [
        {"type": "circle", "x": 1, "y": 2, "radius": 3},
        {"type": "rectangle", "x": 0, "y": 0, "width": 4, "height": 5},
        {"type": "text", "x": 7, "y": 8, "text": "hi"},
    ]


def test_empty_document() -> None:
    assert render_text(()) == ""
    assert export_to_dict(()) == []
