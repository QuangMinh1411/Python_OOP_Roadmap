"""Kiểm tra khóa hợp lệ, lịch sử và bảo vệ trạng thái công khai."""

from dataclasses import FrozenInstanceError
from datetime import datetime, timezone
import unittest
from unittest.mock import patch

if __package__:
    from . import config_manager
else:
    import config_manager

ConfigManager = config_manager.ConfigManager


class ConfigManagerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.config = ConfigManager({"theme": "light", "debug": False, "timeout": 30})

    def test_initial_values_and_allowed_keys(self) -> None:
        self.assertEqual(self.config.theme, "light")
        self.assertEqual(self.config["timeout"], 30)
        self.assertEqual(self.config.allowed_keys, ("theme", "debug", "timeout"))
        self.assertEqual(self.config.history, ())

    def test_both_write_styles_record_history(self) -> None:
        instant = datetime(2026, 12, 17, 8, 0, tzinfo=timezone.utc)
        with patch.object(config_manager, "datetime") as mock_datetime:
            mock_datetime.now.return_value = instant
            self.config.theme = "dark"
            self.config["timeout"] = 60
        self.assertEqual(self.config["theme"], "dark")
        self.assertEqual(self.config.timeout, 60)
        self.assertEqual(
            [(item.key, item.old_value, item.new_value) for item in self.config.history],
            [("theme", "light", "dark"), ("timeout", 30, 60)],
        )
        self.assertTrue(all(item.changed_at == instant for item in self.config.history))

    def test_unknown_keys_do_not_change_state(self) -> None:
        before = self.config.as_dict()
        with self.assertRaises(KeyError):
            _ = self.config["unknown"]
        with self.assertRaises(KeyError):
            self.config["unknown"] = 1
        with self.assertRaises(AttributeError):
            _ = self.config.unknown
        with self.assertRaises(AttributeError):
            self.config.unknown = 1
        self.assertFalse(hasattr(self.config, "unknown"))
        self.assertEqual(self.config.as_dict(), before)
        self.assertEqual(self.config.history, ())

    def test_invalid_key_types(self) -> None:
        for key in (None, 1, True, [], {}):
            with self.subTest(key=key):
                with self.assertRaises(TypeError):
                    _ = self.config[key]
                with self.assertRaises(TypeError):
                    self.config[key] = "value"
        self.assertEqual(self.config.history, ())

    def test_invalid_defaults(self) -> None:
        for defaults in (None, [], "theme"):
            with self.subTest(defaults=defaults):
                with self.assertRaises(TypeError):
                    ConfigManager(defaults)
        with self.assertRaises(TypeError):
            ConfigManager({1: "value"})
        for key in ("", "bad-key", "has space", "class", "_values", "__dict__",
                    "history", "allowed_keys", "as_dict"):
            with self.subTest(key=key):
                with self.assertRaises(ValueError):
                    ConfigManager({key: "value"})

    def test_invalid_values_keep_state_and_history(self) -> None:
        for value, error in (([], TypeError), ({}, TypeError), (set(), TypeError),
                             (object(), TypeError), (float("nan"), ValueError),
                             (float("inf"), ValueError)):
            with self.subTest(value=value):
                with self.assertRaises(error):
                    ConfigManager({"theme": value})
                with self.assertRaises(error):
                    self.config.theme = value
                with self.assertRaises(error):
                    self.config["theme"] = value
                self.assertEqual(self.config.theme, "light")
                self.assertEqual(self.config.history, ())

    def test_equal_assignment_and_type_change(self) -> None:
        self.config.debug = False
        self.assertEqual(self.config.history, ())
        self.config.debug = 0
        self.assertIs(type(self.config.debug), int)
        self.assertEqual(len(self.config.history), 1)
        self.assertIs(self.config.history[0].old_value, False)
        self.config.debug = None
        self.config.debug = 1.5
        self.assertEqual(len(self.config.history), 3)

    def test_snapshots_and_history_cannot_mutate_internal_state(self) -> None:
        self.config.theme = "dark"
        snapshot = self.config.as_dict()
        history = self.config.history
        snapshot["theme"] = "changed outside"
        snapshot["unknown"] = True
        with self.assertRaises(FrozenInstanceError):
            history[0].new_value = "changed outside"
        self.config.theme = "light"
        self.assertEqual(self.config.theme, "light")
        self.assertEqual(self.config.allowed_keys, ("theme", "debug", "timeout"))
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0].new_value, "dark")
        self.assertEqual(len(self.config.history), 2)

    def test_cannot_overwrite_api_or_delete_keys(self) -> None:
        for name in ("history", "allowed_keys", "as_dict", "_values", "_history"):
            with self.subTest(name=name):
                with self.assertRaises(AttributeError):
                    setattr(self.config, name, None)
                with self.assertRaises(AttributeError):
                    delattr(self.config, name)
        with self.assertRaises(AttributeError):
            del self.config.theme
        with self.assertRaises(TypeError):
            del self.config["theme"]
        self.assertEqual(self.config.theme, "light")
        self.assertEqual(self.config.history, ())

    def test_instances_and_input_dict_are_independent(self) -> None:
        defaults = {"theme": "light"}
        first = ConfigManager(defaults)
        second = ConfigManager(defaults)
        defaults["theme"] = "outside"
        defaults["unknown"] = 1
        first.theme = "dark"
        self.assertEqual(second.theme, "light")
        self.assertEqual(second.allowed_keys, ("theme",))
        self.assertEqual(second.history, ())
        self.assertEqual(len(first.history), 1)
        empty = ConfigManager({})
        self.assertEqual(empty.allowed_keys, ())
        with self.assertRaises(AttributeError):
            empty.theme = "dark"


if __name__ == "__main__":
    unittest.main()
