"""Mô phỏng Widget UI trên terminal để thực hành mixin và super()."""

from collections.abc import Callable


class Widget:
    """Lưu tên hiển thị và kết thúc chuỗi render()."""

    def __init__(self, name: str) -> None:
        super().__init__()
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Tên widget phải là chuỗi có nội dung.")
        self.name = name.strip()

    def render(self) -> str:
        return f"{type(self).__name__} [{self.name}]"


class ClickableMixin:
    """Gọi hàm xử lý khi người dùng nhấn vào widget đang bật."""

    def __init__(self, *, on_click: Callable[[], None], **kwargs) -> None:
        if not callable(on_click):
            raise TypeError("on_click phải là đối tượng có thể gọi được.")
        super().__init__(**kwargs)
        self._on_click = on_click
        self._enabled = True

    def enable(self) -> None:
        self._enabled = True

    def disable(self) -> None:
        self._enabled = False

    def click(self) -> bool:
        if not self._enabled:
            return False
        self._on_click()
        return True

    def render(self) -> str:
        state = "bật" if self._enabled else "tắt"
        return f"{super().render()} ({state})"


class ResizableMixin:
    """Giữ kích thước hợp lệ khi khởi tạo và khi thay đổi."""

    def __init__(self, *, width: int, height: int, **kwargs) -> None:
        super().__init__(**kwargs)
        self.resize(width, height)

    @property
    def width(self) -> int:
        return self._width

    @property
    def height(self) -> int:
        return self._height

    def resize(self, width: int, height: int) -> None:
        for value in (width, height):
            if type(value) is not int or value <= 0:
                raise ValueError("Chiều rộng và chiều cao phải là số nguyên dương.")
        self._width, self._height = width, height

    def render(self) -> str:
        return f"{super().render()} {self.width} × {self.height} px"


class Button(ClickableMixin, Widget):
    def __init__(self, label: str, *, on_click: Callable[[], None]) -> None:
        super().__init__(name=label, on_click=on_click)


class Window(ResizableMixin, Widget):
    def __init__(self, title: str, *, width: int = 800, height: int = 600) -> None:
        super().__init__(name=title, width=width, height=height)


def main() -> None:
    window = Window("Soạn thảo")

    def enlarge() -> None:
        window.resize(window.width + 200, window.height + 100)

    button = Button("Phóng to", on_click=enlarge)
    print("Ban đầu:", window.render())
    button.disable()
    handled = button.click()
    print(button.render(), "→ click:", handled, "→", window.render())
    button.enable()
    handled = button.click()
    print(button.render(), "→ click:", handled, "→", window.render())

    for cls in (Button, Window):
        print("MRO:", " → ".join(base.__name__ for base in cls.__mro__))


if __name__ == "__main__":
    main()
