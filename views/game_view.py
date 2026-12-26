"""Черновик GameView: карта, движение почтальона, камера, собаки."""

import arcade

import theme
from constants import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    PLAYER_SPEED,
    PLAYER_SCALE,
    PLAYER_START_X,
    PLAYER_START_Y,
    DOG_SCALE,
)


class GameView(arcade.View):
    def __init__(self):
        super().__init__()

        # карта и сцена
        self.tile_map = arcade.load_tilemap("maps/level_1.tmx", scaling=1.0)
        self.scene = arcade.Scene.from_tilemap(self.tile_map)

        # размеры карты (для ограничения камеры)
        self.map_width = 40 * 64
        self.map_height = 30 * 64

        # --- спавн почтальона из PlayerSpawn ---
        self.player = arcade.Sprite("images/Postmen_1.png", scale=PLAYER_SCALE)
        player_spawns = self.tile_map.object_lists.get("PlayerSpawn")
        if player_spawns:
            p = player_spawns[0].shape
            self.player.center_x = p[0]
            self.player.center_y = p[1]
        else:
            self.player.center_x = PLAYER_START_X
            self.player.center_y = PLAYER_START_Y
        self.player_list = arcade.SpriteList()
        self.player_list.append(self.player)

        self.collision_list = self.scene.get_sprite_list("collision")
        if self.collision_list is None:
            self.collision_list = arcade.SpriteList()
        self.physics_engine = arcade.PhysicsEngineSimple(self.player, self.collision_list)

        # --- собаки из DogSpawns ---
        self.dog_list = arcade.SpriteList()
        dog_spawns = self.tile_map.object_lists.get("DogSpawns")
        if dog_spawns:
            for obj in dog_spawns:
                p = obj.shape
                dog = arcade.Sprite("images/Dog.png", scale=DOG_SCALE)
                dog.center_x = p[0]
                dog.center_y = p[1]
                self.dog_list.append(dog)

        # камера
        self.camera = arcade.camera.Camera2D()
        self.camera.position = (self.player.center_x, self.player.center_y)

        self.keys = set()

    def on_show_view(self):
        self.window.background_color = theme.current().background

    def on_update(self, delta_time: float):
        # движение
        vx = vy = 0
        if arcade.key.A in self.keys or arcade.key.LEFT in self.keys:
            vx -= PLAYER_SPEED
        if arcade.key.D in self.keys or arcade.key.RIGHT in self.keys:
            vx += PLAYER_SPEED
        if arcade.key.W in self.keys or arcade.key.UP in self.keys:
            vy += PLAYER_SPEED
        if arcade.key.S in self.keys or arcade.key.DOWN in self.keys:
            vy -= PLAYER_SPEED

        self.player.change_x = vx
        self.player.change_y = vy
        self.physics_engine.update()
        self.player.center_x = max(32, min(self.player.center_x, self.map_width - 32))
        self.player.center_y = max(32, min(self.player.center_y, self.map_height - 32))

        # камера следует за игроком
        half_w = SCREEN_WIDTH / 2 / self.camera.zoom
        half_h = SCREEN_HEIGHT / 2 / self.camera.zoom
        cam_x = max(half_w, min(self.player.center_x, self.map_width - half_w))
        cam_y = max(half_h, min(self.player.center_y, self.map_height - half_h))
        self.camera.position = (cam_x, cam_y)

    def on_draw(self):
        self.clear()
        self.camera.use()
        self.scene.draw()
        self.player_list.draw()
        self.dog_list.draw()

    def on_key_press(self, key, modifiers):
        self.keys.add(key)

    def on_key_release(self, key, modifiers):
        self.keys.discard(key)