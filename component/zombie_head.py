import pygame
import random
import time

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 964

class ZombieHead(pygame.sprite.Sprite):
    def __init__(self, spawn_data):
        super().__init__()

        # Load các frame zombie đi
        self.walk_images = [
            pygame.image.load(f"img/zome_walk/Walk{i}.png").convert_alpha()
            for i in range(1, 7)
        ]
        self.walk_images = [pygame.transform.scale(img, (80, 100)) for img in self.walk_images]

        # Load các frame zombie chết (12 frame)
        self.dead_images = [
            pygame.image.load(f"img/zome_dead/Dead{i}.png").convert_alpha()
            for i in range(1, 13)   # 12 frame
        ]
        self.dead_images = [pygame.transform.scale(img, (80, 100)) for img in self.dead_images]

        # Frame đầu tiên
        self.frame = 0
        self.image = self.walk_images[self.frame]

        # Spawn ở ngoài rìa trái màn hình
        spawn_x, spawn_y = spawn_data.spawn_point()
        self.rect = self.image.get_rect()
        self.rect.center = (-100, spawn_y)

        # Tốc độ đi
        self.speed = 1

        # Animation delay (ms)
        self.frame_delay = 50
        self.last_update = pygame.time.get_ticks()

        # Mask cho collision
        self.mask = pygame.mask.from_surface(self.image)

        # Âm thanh khi bị đập
        self.kill_audio = pygame.mixer.Sound("audio/punch.wav")

        # Trạng thái zombie
        self.is_dead = False

    def on_smashed(self):
        """Khi zombie bị đánh chết"""
        self.is_dead = True
        self.frame = 0
        self.image = self.dead_images[self.frame]
        self.last_update = pygame.time.get_ticks()
        self.kill_audio.play()
        self.mask = pygame.mask.from_surface(self.image)

    def update(self):
        now = pygame.time.get_ticks()
        if now - self.last_update >= self.frame_delay:
            self.last_update = now
            if not self.is_dead:
                # Animation đi
                self.frame = (self.frame + 1) % len(self.walk_images)
                self.image = self.walk_images[self.frame]
            else:
                # Animation chết 12 frame
                if self.frame < len(self.dead_images) - 1:
                    self.frame += 1
                    self.image = self.dead_images[self.frame]
                    self.mask = pygame.mask.from_surface(self.image)
                else:
                    # Hết 12 frame -> xóa zombie
                    self.kill()

        # Di chuyển nếu còn sống
        if not self.is_dead:
            self.rect.x += self.speed

        # Nếu đi ra ngoài màn hình -> xóa
        if self.rect.left > SCREEN_WIDTH:
            self.kill()

    def check_hit(self, pos):
        offset_x = pos[0] - self.rect.x
        offset_y = pos[1] - self.rect.y
        if 0 <= offset_x < self.rect.width and 0 <= offset_y < self.rect.height:
            if self.mask.get_at((offset_x, offset_y)):
                return True
        return False
