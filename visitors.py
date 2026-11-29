from abc import ABC, abstractmethod

from models import Circle, Rectangle, TextLabel


class ShapeVisitor(ABC):
    """Операция над фигурами. Свой метод для каждого типа фигуры."""

    @abstractmethod
    def visit_circle(self, circle: Circle): ...

    @abstractmethod
    def visit_rectangle(self, rectangle: Rectangle): ...

    @abstractmethod
    def visit_text_label(self, label: TextLabel): ...


class TextRenderVisitor(ShapeVisitor):
    def visit_circle(self, circle: Circle) -> str:
        return (
            f"Circle(center=({circle.center.x}, {circle.center.y}), "
            f"radius={circle.radius}, fill={circle.style.fill})"
        )

    def visit_rectangle(self, rectangle: Rectangle) -> str:
        return (
            f"Rectangle(top_left=({rectangle.top_left.x}, {rectangle.top_left.y}), "
            f"size={rectangle.width}x{rectangle.height}, fill={rectangle.style.fill})"
        )

    def visit_text_label(self, label: TextLabel) -> str:
        return (
            f"Text(position=({label.position.x}, {label.position.y}), "
            f"text={label.text!r}, font={label.style.font_family})"
        )


class DictExportVisitor(ShapeVisitor):
    def visit_circle(self, circle: Circle) -> dict[str, object]:
        return {
            "type": "circle",
            "x": circle.center.x,
            "y": circle.center.y,
            "radius": circle.radius,
        }

    def visit_rectangle(self, rectangle: Rectangle) -> dict[str, object]:
        return {
            "type": "rectangle",
            "x": rectangle.top_left.x,
            "y": rectangle.top_left.y,
            "width": rectangle.width,
            "height": rectangle.height,
        }

    def visit_text_label(self, label: TextLabel) -> dict[str, object]:
        return {
            "type": "text",
            "x": label.position.x,
            "y": label.position.y,
            "text": label.text,
        }


def render_text(shapes) -> str:
    visitor = TextRenderVisitor()
    return "\n".join(shape.accept(visitor) for shape in shapes)


def export_to_dict(shapes) -> list[dict[str, object]]:
    visitor = DictExportVisitor()
    return [shape.accept(visitor) for shape in shapes]
