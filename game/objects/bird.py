import pygame

class Bird:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.velocity = 0
        self.width = 30
        self.height = 30

    def flap(self):
        self.velocity = -8
    
    def update(self):
        self.velocity += 0.5
        self.y += self.velocity
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)