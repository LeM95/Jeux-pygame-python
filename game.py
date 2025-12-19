import pygame
import random
from constants import *
from data import ARTIFACTS, SWORD_PRICES, SWORD_DAMAGE
from player import Player
from mob import Mob
from widget import Widget
from save_manager import SaveManager

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Archeologie Mythologique")
        self.clock = pygame.time.Clock()
        self.running = True
        self.player = Player()
        self.mobs = []
        self.show_inventory = False
        self.show_shop = False
        self.dig_cooldown = 0
        self.show_death_menu = False
        self.mob_attack_cooldown = 0

        # Notification d'artefact trouve
        self.artifact_notification = None
        self.artifact_notification_timer = 0

        # Animation de la pelle
        self.show_shovel = False
        self.shovel_timer = 0

        # Widget pour l'interface
        self.widget = Widget()

        # Gestionnaire de sauvegarde des meilleurs scores
        self.save_manager = SaveManager()

        # Charger l'image de fond
        try:
            self.ground_image = pygame.image.load("assets/images_eval/ground.png")
            self.ground_image = pygame.transform.scale(self.ground_image, (SCREEN_WIDTH, SCREEN_HEIGHT))
        except:
            self.ground_image = None

    def dig(self):
        """Fonction pour creuser et trouver des artefacts"""
        if self.dig_cooldown > 0:
            return

        self.dig_cooldown = DIG_COOLDOWN

        # Animation de la pelle
        self.show_shovel = True
        self.shovel_timer = 30

        # Chances de trouver quelque chose
        rand = random.random()

        if rand < MOB_SPAWN_CHANCE:
            mob = Mob(
                random.randint(0, SCREEN_WIDTH - MOB_WIDTH),
                random.randint(0, SCREEN_HEIGHT - MOB_HEIGHT)
            )
            self.mobs.append(mob)
        elif rand < ARTIFACT_CHANCE:
            # Determiner la rarete
            rarity_roll = random.random()
            if rarity_roll < COMMON_CHANCE:
                rarity = "common"
            elif rarity_roll < RARE_CHANCE:
                rarity = "rare"
            elif rarity_roll < EPIC_CHANCE:
                rarity = "epic"
            else:
                rarity = "legendary"

            # Choisir un artefact aleatoire
            artifact = random.choice(ARTIFACTS[rarity])
            self.player.inventory.append(artifact)

            # Determiner le gain de pieces
            if rarity == "common":
                coins_gained = COMMON_COINS
            elif rarity == "rare":
                coins_gained = RARE_COINS
            elif rarity == "epic":
                coins_gained = EPIC_COINS
            else:
                coins_gained = LEGENDARY_COINS

            # Donner des pieces
            self.player.coins += coins_gained

            # Afficher notification avec le gain
            self.artifact_notification = {
                "rarity": rarity,
                "name": artifact["name"],
                "coins": coins_gained
            }
            self.artifact_notification_timer = 120  # 2 secondes

    def attack(self):
        """Attaquer les mobs proches"""
        damage = SWORD_DAMAGE[self.player.sword]

        for mob in self.mobs[:]:
            # Verifier si le mob est proche
            distance = ((mob.x - self.player.x) ** 2 + (mob.y - self.player.y) ** 2) ** 0.5
            if distance < ATTACK_RANGE:
                mob.hp -= damage
                if mob.hp <= 0:
                    self.mobs.remove(mob)
                    self.player.coins += MOB_KILL_COINS

    def mob_attack(self):
        """Les mobs attaquent le joueur s'ils sont proches"""
        # Cooldown pour eviter le one-shot
        if self.mob_attack_cooldown > 0:
            return

        dammage_mob = MOB_DAMMAGE
        for mob in self.mobs[:]:
            # Verifier si le mob est proche du joueur
            distance = ((mob.x - self.player.x) ** 2 + (mob.y - self.player.y) ** 2) ** 0.5
            if distance < 40:  # Contact direct
                health = self.player.dammage_life(dammage_mob)
                self.mob_attack_cooldown = 60  # 1 seconde entre chaque attaque
                if health <= 0:
                    # Sauvegarder les meilleurs scores
                    self.save_manager.update_best_scores(
                        self.player.coins,
                        len(self.player.inventory)
                    )
                    self.show_death_menu = True
                    self.running = False
                break  # Une seule attaque a la fois

    def buy_sword(self, sword_type):
        """Acheter une epee"""
        price = SWORD_PRICES[sword_type]
        if self.player.coins >= price:
            self.player.coins -= price
            self.player.sword = sword_type

    def restart_game(self):
        """Redemarrer le jeu"""
        self.player = Player()
        self.mobs = []
        self.show_death_menu = False
        self.running = True
        self.dig_cooldown = 0
        self.mob_attack_cooldown = 0
        self.artifact_notification = None
        self.artifact_notification_timer = 0
        self.show_shovel = False
        self.shovel_timer = 0

    def run(self):
        """Boucle principale du jeu"""
        game_loop = True
        while game_loop:
            self.clock.tick(FPS)

            # Si menu de mort affiche
            if self.show_death_menu:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        game_loop = False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_r:
                            self.restart_game()
                        elif event.key == pygame.K_q:
                            game_loop = False

                # Afficher le menu de mort avec les meilleurs scores
                self.widget.draw_death_menu(
                    self.screen,
                    self.player,
                    self.save_manager.get_best_coins(),
                    self.save_manager.get_best_artifacts()
                )
                pygame.display.flip()
                continue

            # Evenements
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_loop = False
                    self.running = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.dig()
                    if event.key == pygame.K_e:
                        self.attack()
                    if event.key == pygame.K_i:
                        self.show_inventory = not self.show_inventory
                        self.show_shop = False
                    if event.key == pygame.K_p:
                        self.show_shop = not self.show_shop
                        self.show_inventory = False

                    # Acheter des epees
                    if self.show_shop:
                        if event.key == pygame.K_1:
                            self.buy_sword("wood")
                        elif event.key == pygame.K_2:
                            self.buy_sword("iron")
                        elif event.key == pygame.K_3:
                            self.buy_sword("gold")
                        elif event.key == pygame.K_4:
                            self.buy_sword("diamond")

            # Attaques des mobs
            self.mob_attack()

            # Ne pas bouger si un menu est ouvert
            if not self.show_inventory and not self.show_shop:
                keys = pygame.key.get_pressed()
                self.player.move(keys)

                # Mouvement des mobs
                for mob in self.mobs:
                    mob.move_towards_player(self.player)

            # Diminuer les timers
            if self.dig_cooldown > 0:
                self.dig_cooldown -= 1
            if self.shovel_timer > 0:
                self.shovel_timer -= 1
            else:
                self.show_shovel = False
            if self.artifact_notification_timer > 0:
                self.artifact_notification_timer -= 1
            else:
                self.artifact_notification = None
            if self.mob_attack_cooldown > 0:
                self.mob_attack_cooldown -= 1

            # Dessin
            if self.ground_image:
                self.screen.blit(self.ground_image, (0, 0))
            else:
                self.screen.fill(GREEN)  # Sol vert si pas d'image

            # Dessiner le joueur
            self.player.draw(self.screen)

            # Dessiner les mobs
            for mob in self.mobs:
                mob.draw(self.screen)

            # Interface utilisateur
            self.widget.draw_top_ui(self.screen, self.player)
            self.widget.draw_equipment_boxes(self.screen, self.player)
            self.widget.draw_help_text(self.screen)

            # Animation de la pelle
            if self.show_shovel:
                self.widget.draw_shovel_animation(self.screen, self.player)

            # Popup d'artefact trouve
            if self.artifact_notification:
                self.widget.draw_artifact_popup(self.screen, self.artifact_notification)

            # Menus
            if self.show_inventory:
                self.widget.draw_inventory(self.screen, self.player)

            if self.show_shop:
                self.widget.draw_shop(self.screen, self.player)

            pygame.display.flip()

        pygame.quit()
