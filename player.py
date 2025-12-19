import pygame
from constants import *

class Player:
    def __init__(self):
        self.x = SCREEN_WIDTH // 2
        self.y = SCREEN_HEIGHT // 2
        self.width = PLAYER_WIDTH
        self.height = PLAYER_HEIGHT
        self.speed = PLAYER_SPEED
        self.coins = 0
        self.inventory = []
        self.sword = "wood"
        self.health = 5

        # Charger l'image du joueur
        try:
            self.image = pygame.image.load("assets/images_eval/player.png")
            self.image = pygame.transform.scale(self.image, (self.width, self.height))
        except:
            self.image = None

    def move(self, keys):
        if keys[pygame.K_LEFT] or keys[pygame.K_q]:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed
        if keys[pygame.K_UP] or keys[pygame.K_z]:
            self.y -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.y += self.speed

        # Limites de l'ecran
        self.x = max(0, min(self.x, SCREEN_WIDTH - self.width))
        self.y = max(0, min(self.y, SCREEN_HEIGHT - self.height))

    def draw(self, screen):
        # Afficher l'image ou un rectangle
        if self.image:
            screen.blit(self.image, (self.x, self.y))
        else:
            pygame.draw.rect(screen, BLUE, (self.x, self.y, self.width, self.height))
    def dammage_life(self,dammage):
        self.health-=dammage
        return self.health