import pygame

class Pipe:
    def __init__(self, x, gap_y, gap_size= 160, width=60, speed=3):
        self.x = x
        self.gap_y = gap_y
        self.gap_size = gap_size
        self.width = width
        self.speed = speed
        self.passed = False

    def update(self):
        self.x -= self.speed
    
    def get_upper_rect(self):
        top_height = self.gap_y - self.gap_size // 2
        return pygame.Rect(self.x, 0, self.width, top_height)
    
    def get_lower_rect(self, screen_height):
        bottom_y = self.gap_y + self.gap_size // 2
        return pygame.Rect(self.x, bottom_y, self.width, 600 - bottom_y)