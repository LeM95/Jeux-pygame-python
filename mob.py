import pygame
from constants import *

class Mob:
    # Image partagee par tous les mobs
    image = None

    @classmethod
    def load_image(cls):
        if cls.image is None:
            try:
                cls.image = pygame.image.load("assets/images_eval/mob.png")
                cls.image = pygame.transform.scale(cls.image, (MOB_WIDTH, MOB_HEIGHT))
            except:
                pass

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = MOB_WIDTH
        self.height = MOB_HEIGHT
        self.hp = MOB_HP
        self.speed = MOB_SPEED

        # Charger l'image si pas encore fait
        Mob.load_image()

    def move_towards_player(self, player):
        # Mouvement simple vers le joueur
        if self.x < player.x:
            self.x += self.speed
        elif self.x > player.x:
            self.x -= self.speed

        if self.y < player.y:
            self.y += self.speed
        elif self.y > player.y:
            self.y -= self.speed

    def draw(self, screen):
        # Afficher l'image ou un rectangle
        if Mob.image:
            screen.blit(Mob.image, (self.x, self.y))
        else:
            pygame.draw.rect(screen, RED, (self.x, self.y, self.width, self.height))

        # Barre de vie
        pygame.draw.rect(screen, RED, (self.x, self.y - 10, self.width, 5))
        pygame.draw.rect(screen, GREEN, (self.x, self.y - 10, self.width * (self.hp / MOB_HP), 5))
