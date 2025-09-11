import pygame

class Hammer(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        # Load hình búa
        self.image = pygame.image.load("img/hammer.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (80, 80))  # chỉnh size cho phù hợp
        self.rect = self.image.get_rect()
        self.rect.center = pos

        # Thời gian tồn tại hiệu ứng (ms)
        self.spawn_time = pygame.time.get_ticks()
        self.duration = 150  # búa hiển thị trong 150ms

    def update(self):
        # Sau duration thì xóa khỏi game
        now = pygame.time.get_ticks()
        if now - self.spawn_time > self.duration:
            self.kill()
