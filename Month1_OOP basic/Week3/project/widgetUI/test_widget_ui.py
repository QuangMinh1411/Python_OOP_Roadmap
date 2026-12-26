"""Kiểm tra hành vi của widget và thứ tự phối hợp giữa các mixin."""

import unittest
from unittest.mock import Mock

if __package__:
    from .widget_ui import Button, ClickableMixin, ResizableMixin, Widget, Window
else:
    from widget_ui import Button, ClickableMixin, ResizableMixin, Widget, Window


class WidgetTests(unittest.TestCase):
    def test_shared_name_and_render(self) -> None:
        widgets = [Widget("  Gốc "), Button(" Lưu ", on_click=Mock()), Window(" Tệp ")]
        self.assertEqual(
            [widget.render() for widget in widgets],
            ["Widget [Gốc]", "Button [Lưu] (bật)", "Window [Tệp] 800 × 600 px"],
        )
        with self.assertRaises(ValueError):
            Button("  ", on_click=Mock())
        with self.assertRaises(ValueError):
            Window("")

    def test_click_resizes_window_only_when_enabled(self) -> None:
        window = Window("Soạn thảo")

        def enlarge() -> None:
            window.resize(window.width + 200, window.height + 100)

        button = Button("Phóng to", on_click=enlarge)
        button.disable()
        self.assertFalse(button.click())
        self.assertEqual((window.width, window.height), (800, 600))
        button.enable()
        self.assertTrue(button.click())
        self.assertEqual((window.width, window.height), (1000, 700))

    def test_callback_errors_reach_caller(self) -> None:
        with self.assertRaises(TypeError):
            Button("Lưu", on_click=None)
        button = Button("Lưu", on_click=Mock(side_effect=OSError("Hết dung lượng")))
        with self.assertRaisesRegex(OSError, "Hết dung lượng"):
            button.click()

    def test_invalid_resize_preserves_both_dimensions(self) -> None:
        window = Window("Ảnh", width=640, height=480)
        for invalid in (0, -1, True, 1.5, "500"):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    Window("Ảnh", width=invalid)
                with self.assertRaises(ValueError):
                    window.resize(900, invalid)
                self.assertEqual((window.width, window.height), (640, 480))

    def test_mixin_order_changes_render_but_keeps_both_behaviors(self) -> None:
        class Panel(ClickableMixin, ResizableMixin, Widget):
            pass

        class OtherPanel(ResizableMixin, ClickableMixin, Widget):
            pass

        for cls, suffix in [(Panel, "300 × 200 px (bật)"), (OtherPanel, "(bật) 300 × 200 px")]:
            with self.subTest(cls=cls):
                action = Mock()
                panel = cls(name="Ảnh", width=100, height=100, on_click=action)
                panel.resize(300, 200)
                self.assertTrue(panel.click())
                action.assert_called_once_with()
                self.assertEqual(panel.render(), f"{cls.__name__} [Ảnh] {suffix}")


if __name__ == "__main__":
    unittest.main()
