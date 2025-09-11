import sys
import pygame
from pygame.locals import *
from component.spawn_data import SpawnData
from component.game_stats import GameStat
from component.zombie_head import ZombieHead
from component.hammer import Hammer
import random
import time

# Screen resolution
SCREEN_WIDTH = 1080
SCREEN_HEIGHT = 750

class App:
    """
    Handle execution of the game loop.
    """

    def __init__(self):
        """
        Construct the app.
        """
        self.__is_running = True
        self.__displaying_surface = None
        self.size = self.width, self.height = SCREEN_WIDTH, SCREEN_HEIGHT
        self.__background = None
        self.all_sprites = pygame.sprite.Group()
        self.hammer_sprites = pygame.sprite.Group()
        self.spawn_data = SpawnData()
        self.spawn_timer = 1000
        self.__game_stat = GameStat()

    def on_init(self):
        """
        Init pygame and create gameplay window.
        """
        pygame.init()
        self.__displaying_surface = pygame.display.set_mode(self.size)
        
        # Tải hình nền và thay đổi kích thước cho vừa cửa sổ
        self.__background = pygame.image.load('img/background.png').convert()
        self.__background = pygame.transform.scale(self.__background, (self.width, self.height))
        
        return self.__displaying_surface
    def spawn_zombie(self):
        """
        Spawn a new zombie at a random location.
        """
        zombie = ZombieHead(self.spawn_data)
        self.all_sprites.add(zombie)

    def on_event(self, event):
        """
        Handle system event.

        :param event Event: Event to handle
        """
        if event.type == pygame.QUIT:
            self.__is_running = False
        
        # Cập nhật bảng điểm 
        elif event.type == pygame.MOUSEBUTTONDOWN:            
            # Tạo búa tại vị trí click
            hammer = Hammer(event.pos)
            self.hammer_sprites.add(hammer)

            # Kiểm tra trúng zombie
            hit_any = False
            for sprite in self.all_sprites:
                if isinstance(sprite, ZombieHead) and sprite.check_hit(event.pos):
                    sprite.on_smashed()
                    self.__game_stat.update_score(hit=True)
                    hit_any = True

            if not hit_any:
                self.__game_stat.update_score(hit=False)


    def on_loop(self):
        """
        Updating the game world each frame.
        """
        if time.time() > self.spawn_timer:
            self.spawn_zombie()
            self.spawn_timer = time.time() + random.uniform(1, 3)  # Reset spawn timer
        for sprite in self.all_sprites:
            sprite.update()  # Gọi phương thức update của mỗi sprite
        self.all_sprites.update()
        self.all_sprites.update()
        self.hammer_sprites.update()

    def on_render(self):
        """
        Rendering the game each frame.
        """
        self.__displaying_surface.blit(self.__background, (0, 0))
        self.all_sprites.draw(self.__displaying_surface)
        self.hammer_sprites.draw(self.__displaying_surface)   # vẽ búa chồng lên
        self.__game_stat.display_stat(self.__displaying_surface)
        pygame.display.flip()


    def on_cleanup(self):
        """
        Clean up the app after being closed.
        """
        pygame.quit()
        sys.exit()

    def on_execute(self):
        """
        Handle the gameplay loop.
        """
        if self.on_init() is None:
            self.__is_running = False

        clock = pygame.time.Clock()  # Thêm clock để giới hạn FPSx``

        while self.__is_running:
            for event in pygame.event.get():
                self.on_event(event)

            self.on_loop()
            self.on_render()

            clock.tick(30)  # Giới hạn 60 FPS (mặc định game mượt mà)


if __name__ == "__main__":
    the_app = App()
    the_app.on_execute()
