"""Временное окно просмотра карты (позже заменится на GameView)."""

import arcade
from constants import PLAYER_START_X, PLAYER_START_Y


class MapView(arcade.View):
    def __init__(self):
        super().__init__()
        self.tile_map = arcade.load_tilemap("maps/level_1.tmx", scaling=1.0)
        self.scene = arcade.Scene.from_tilemap(self.tile_map)
        self.camera = arcade.camera.Camera2D()
        self.camera.position = (640, 30 * 64 - 360)

        self.player_list = arcade.SpriteList()
        self.player = arcade.Sprite("images/Postmen_1.png", scale=1.0)
        self.player.center_x = PLAYER_START_X
        self.player.center_y = PLAYER_START_Y
        self.player_list.append(self.player)

    def on_draw(self):
        self.clear()
        self.camera.use()
        self.scene.draw()
        self.player_list.draw()