"""Модуль цветовых тем оформления."""

import arcade

# Текущая тема: True — светлая, False — тёмная
_is_light = False


class Theme:
    """Набор цветов для текущей темы."""

    def __init__(self, is_light: bool):
        self.is_light = is_light
        if is_light:
            self.background = arcade.color.CREAM
            self.text = arcade.color.DARK_SLATE_GRAY
            self.accent = arcade.color.ORANGE_RED
            self.secondary = arcade.color.SLATE_GRAY
        else:
            self.background = arcade.color.DARK_SLATE_GRAY
            self.text = arcade.color.WHITE_SMOKE
            self.accent = arcade.color.ORANGE
            self.secondary = arcade.color.LIGHT_GRAY


def is_light() -> bool:
    return _is_light


def toggle() -> None:
    """Переключить тему."""
    global _is_light
    _is_light = not _is_light


def current() -> Theme:
    """Вернуть текущую тему."""
    return Theme(_is_light)