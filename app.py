from document import DrawingDocument, History
from models import Circle, Point, Rectangle, Style, TextLabel
from visitors import export_to_dict, render_text


def build_demo_document() -> DrawingDocument:
    document = DrawingDocument()

    style_1 = Style(stroke="navy", fill="lightblue", stroke_width=2)
    style_2 = Style(stroke="navy", fill="lightblue", stroke_width=2)

    document.add(Circle(Point(10, 10), 5, style_1))
    document.add(Rectangle(Point(20, 15), 30, 10, style_2))
    document.add(TextLabel(Point(5, 40), "Design Patterns", Style(font_family="serif")))

    return document


def main() -> None:
    document = build_demo_document()
    history = History(document)

    print("TEXT RENDER (Visitor)")
    print(render_text(document.shapes()))
    print()
    print("DICT EXPORT (Visitor)")
    print(export_to_dict(document.shapes()))
    print()

    history.backup()
    document.move_all(100, 100)
    print("AFTER move_all(100, 100)")
    print(render_text(document.shapes()))
    print()

    history.undo()
    print("AFTER undo (Memento)")
    print(render_text(document.shapes()))


if __name__ == "__main__":
    main()
