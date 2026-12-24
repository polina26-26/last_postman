"""Стартовое окно игры Last Postman."""

import arcade

import theme
from constants import SCREEN_WIDTH, SCREEN_HEIGHT


class StartView(arcade.View):
    """Стартовое окно игры."""

    def __init__(self):
        super().__init__()
        self.time = 0.0
        self.show_hint = True

        t = theme.current()
        self.title_text = arcade.Text(
            "LAST POSTMAN",
            SCREEN_WIDTH / 2,
            SCREEN_HEIGHT / 2 + 100,
            t.accent,
            font_size=64,
            anchor_x="center",
            anchor_y="center",
            bold=True,
        )
        self.subtitle_text = arcade.Text(
            "Доставь письмо через город!",
            SCREEN_WIDTH / 2,
            SCREEN_HEIGHT / 2 + 20,
            t.text,
            font_size=24,
            anchor_x="center",
            anchor_y="center",
        )
        self.hint_text = arcade.Text(
            "Нажми Enter / Space или кликни, чтобы начать",
            SCREEN_WIDTH / 2,
            SCREEN_HEIGHT / 2 - 80,
            t.secondary,
            font_size=20,
            anchor_x="center",
            anchor_y="center",
        )
        self.theme_text = arcade.Text(
            "T — сменить тему",
            SCREEN_WIDTH / 2,
            60,
            t.secondary,
            font_size=16,
            anchor_x="center",
            anchor_y="center",
        )

    def _apply_theme(self):
        t = theme.current()
        self.window.background_color = t.background
        self.title_text.color = t.accent
        self.subtitle_text.color = t.text
        self.hint_text.color = t.secondary
        self.theme_text.color = t.secondary

    def on_show_view(self):
        self._apply_theme()

    def on_update(self, delta_time: float):
        self.time += delta_time
        self.show_hint = int(self.time / 0.8) % 2 == 0

    def on_draw(self):
        self.clear()
        self.title_text.draw()
        self.subtitle_text.draw()
        if self.show_hint:
            self.hint_text.draw()
        self.theme_text.draw()

    def _start_game(self):
        # Позже здесь будет переход к GameView; пока просто остаёмся на старте
        self.window.show_view(self)

    def on_key_press(self, key, modifiers):
        if key in (arcade.key.ENTER, arcade.key.SPACE):
            self._start_game()
        elif key == arcade.key.T:
            theme.toggle()
            self._apply_theme()

    def on_mouse_press(self, x, y, button, modifiers):
        self._start_game()