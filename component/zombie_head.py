import pygame
import random
import time

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 964

class ZombieHead(pygame.sprite.Sprite):
    def __init__(self, spawn_data):
        super().__init__()

        # Load các frame zombie
        self.images = [
            pygame.image.load("img/zome_walk/Walk1.png").convert_alpha(),
            pygame.image.load("img/zome_walk/Walk2.png").convert_alpha(),
            pygame.image.load("img/zome_walk/Walk3.png").convert_alpha(),
            pygame.image.load("img/zome_walk/Walk4.png").convert_alpha(),
            pygame.image.load("img/zome_walk/Walk5.png").convert_alpha(),
            pygame.image.load("img/zome_walk/Walk6.png").convert_alpha(),
        ]

        # Resize nếu cần
        self.images = [pygame.transform.scale(img, (80, 100)) for img in self.images]

        # Frame đầu tiên
        self.frame = 0
        self.image = self.images[self.frame]

        # Spawn ở ngoài rìa trái màn hình
        spawn_x, spawn_y = spawn_data.spawn_point()
        self.rect = self.image.get_rect()
        self.rect.center = (-100, spawn_y)  # ngoài màn hình trái

        # Tốc độ đi sang phải
        self.speed = 1

        # Animation delay (ms)
        self.frame_delay = 50   # đổi frame mỗi 150ms (≈ 6fps)
        self.last_update = pygame.time.get_ticks()

        # Mask cho collision
        self.mask = pygame.mask.from_surface(self.image)

        # Âm thanh khi bị đập
        self.kill_audio = pygame.mixer.Sound("audio/punch.wav")

    def on_smashed(self):
        self.kill_audio.play()
        self.kill()

    def update(self):
        # Animation theo thời gian
        now = pygame.time.get_ticks()
        if now - self.last_update >= self.frame_delay:
            self.last_update = now
            self.frame = (self.frame + 1) % len(self.images)
            self.image = self.images[self.frame]

        # Di chuyển từ trái sang phải
        self.rect.x += self.speed

        # Nếu đi ra khỏi màn hình phải thì xóa
        if self.rect.left > SCREEN_WIDTH:
            self.kill()

    def check_hit(self, pos):
        offset_x = pos[0] - self.rect.x
        offset_y = pos[1] - self.rect.y
        if 0 <= offset_x < self.rect.width and 0 <= offset_y < self.rect.height:
            if self.mask.get_at((offset_x, offset_y)):
                return True
        return False
