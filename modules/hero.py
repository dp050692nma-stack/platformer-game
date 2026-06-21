import pygame 
from .image import Sprite

class Hero(Sprite):
    def __init__(self, width, height, image_name, x, y, speed):
        Sprite.__init__(self, width, height, image_name, x, y)
        self.SPEED = speed
    def move(self):
        self.LIST_KEYS = pygame.key.get_pressed()
        if self.LIST_KEYS[pygame.K_d]:
            self.X += self.SPEED

hero = Hero(width=80, height=80, image_name="hero.png", x= 100, y= 100, speed= 7)