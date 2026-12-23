from constants import SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE, PLAYER_SCALE, DOG_SCALE
import arcade
from pyglet.graphics import Batch
import random


class Player(arcade.Sprite):
    def __init__(self):
        super().__init__()

        self.scale = PLAYER_SCALE

        self.idle_texture = arcade.load_texture("")
        self.texture = self.idle_texture

        self.walk_textures = []
        for i in range(8):
            new_texture = arcade.load_texture(
                f"")
            self.walk_textures.append(new_texture)

        self.idle_left = self.idle_texture.flip_horizontally()

        self.current_texture = 0
        self.texture_change_time = 0.0
        self.texture_change_delay = 0.1
        self.is_walking = False
        self.face_right = True

    def update_animation(self, delta_time: float = 1 / 60):
        if self.is_walking:
            self.texture_change_time += delta_time
            if self.texture_change_time > self.texture_change_delay:
                self.texture_change_time = 0
                self.current_texture = (self.current_texture + 1) % len(self.walk_textures)
                if self.face_right:
                    self.texture = self.walk_textures[self.current_texture]
                else:
                    self.texture = self.walk_textures[self.current_texture].flip_horizontally()
        else:
            self.texture = self.idle_texture if self.face_right else self.idle_left



class Dog(arcade.Sprite):
    def __init__(self):
        super().__init__()
        self.scale = DOG_SCALE

        self.idle_texture = arcade.load_texture("")
        self.texture = self.idle_texture


class StartView(arcade.View):
    ...


class GameM:
    pass


def main():
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    window.show_view(StartView())
    arcade.run()


if __name__ == "__main__":
    main()
