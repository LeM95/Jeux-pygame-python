import pygame
from constants import *

class Widget:
    def __init__(self):
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)

        # Charger les images
        self.load_images()

    def load_images(self):
        """Charger toutes les images necessaires pour les widgets"""
        # Image de la pelle
        try:
            self.shovel_image = pygame.image.load("assets/images_eval/shovel.png")
            self.shovel_image = pygame.transform.scale(self.shovel_image, (50, 50))
        except:
            self.shovel_image = None

        # Images des artefacts
        self.artifact_images = {}
        for rarity in ["common", "rare", "epic", "legendary"]:
            try:
                img = pygame.image.load(f"assets/images_eval/artifact_{rarity}.png")
                self.artifact_images[rarity] = pygame.transform.scale(img, (150, 150))
            except:
                self.artifact_images[rarity] = None

        # Images des epees
        self.sword_images = {}
        for sword_type in ["wood", "iron", "gold", "diamond"]:
            try:
                img = pygame.image.load(f"assets/images_eval/sword_{sword_type}.png")
                self.sword_images[sword_type] = pygame.transform.scale(img, (70, 70))
            except:
                self.sword_images[sword_type] = None

        # Image du coeur
        try:
            self.heart_image = pygame.image.load("assets/images_eval/health.png")
            self.heart_image = pygame.transform.scale(self.heart_image, (40, 40))
        except:
            self.heart_image = None

        # Image de la piece
        try:
            self.coin_image = pygame.image.load("assets/images_eval/coin.png")
            self.coin_image = pygame.transform.scale(self.coin_image, (30, 30))
        except:
            self.coin_image = None

    def draw_top_ui(self, screen, player):
        """Dessiner l'interface en haut (pieces, artefacts, vie)"""
        # Pieces avec image
        if self.coin_image:
            screen.blit(self.coin_image, (10, 10))
            coins_text = self.small_font.render(str(player.coins), True, WHITE)
            screen.blit(coins_text, (50, 15))
        else:
            coins_text = self.small_font.render(f"Pieces: {player.coins}", True, WHITE)
            screen.blit(coins_text, (10, 10))

        # Artefacts
        items_text = self.small_font.render(f"Artefacts: {len(player.inventory)}", True, WHITE)
        screen.blit(items_text, (10, 50))

        # Vie avec coeurs
        for i in range(player.health):
            if self.heart_image:
                screen.blit(self.heart_image, (10 + i * 45, 85))
            else:
                pygame.draw.circle(screen, RED, (25 + i * 25, 100), 8)

    def draw_equipment_boxes(self, screen, player):
        """Dessiner les cases d'equipement en bas (epee et pelle)"""
        panel_y = SCREEN_HEIGHT - 100
        box_size = 80
        box_spacing = 20

        # Position centrale
        total_width = (box_size * 2) + box_spacing
        start_x = SCREEN_WIDTH // 2 - total_width // 2

        # Case de l'epee (E)
        sword_box_x = start_x
        sword_box_y = panel_y

        # Fond blanc avec bordure arrondie
        pygame.draw.rect(screen, WHITE, (sword_box_x, sword_box_y, box_size, box_size), border_radius=10)
        pygame.draw.rect(screen, BLACK, (sword_box_x, sword_box_y, box_size, box_size), 2, border_radius=10)

        # Image de l'epee centree
        if self.sword_images[player.sword]:
            sword_img_x = sword_box_x + (box_size - 50) // 2
            sword_img_y = sword_box_y + 5
            sword_img_resized = pygame.transform.scale(self.sword_images[player.sword], (50, 50))
            screen.blit(sword_img_resized, (sword_img_x, sword_img_y))

        # Touche E en bas
        key_text = self.small_font.render("E", True, BLACK)
        key_x = sword_box_x + box_size // 2 - key_text.get_width() // 2
        screen.blit(key_text, (key_x, sword_box_y + box_size - 25))

        # Case de la pelle (ESPACE)
        shovel_box_x = start_x + box_size + box_spacing
        shovel_box_y = panel_y

        # Fond blanc avec bordure arrondie
        pygame.draw.rect(screen, WHITE, (shovel_box_x, shovel_box_y, box_size, box_size), border_radius=10)
        pygame.draw.rect(screen, BLACK, (shovel_box_x, shovel_box_y, box_size, box_size), 2, border_radius=10)

        # Image de la pelle centree
        if self.shovel_image:
            shovel_img_x = shovel_box_x + (box_size - 50) // 2
            shovel_img_y = shovel_box_y + 5
            shovel_img_resized = pygame.transform.scale(self.shovel_image, (50, 50))
            screen.blit(shovel_img_resized, (shovel_img_x, shovel_img_y))

        # Touche ESPACE en bas
        space_text = self.small_font.render("SPC", True, BLACK)
        space_x = shovel_box_x + box_size // 2 - space_text.get_width() // 2
        screen.blit(space_text, (space_x, shovel_box_y + box_size - 25))

    def draw_shovel_animation(self, screen, player):
        """Dessiner l'animation de la pelle a cote du joueur"""
        if self.shovel_image:
            shovel_x = player.x + player.width + 10
            shovel_y = player.y
            screen.blit(self.shovel_image, (shovel_x, shovel_y))

    def draw_artifact_popup(self, screen, artifact_notification):
        """Dessiner la popup d'artefact trouve"""
        rarity = artifact_notification["rarity"]
        name = artifact_notification["name"]
        coins = artifact_notification["coins"]

        # Couleur selon rarete
        if rarity == "common":
            color = WHITE
            bg_color = (200, 200, 200)
        elif rarity == "rare":
            color = GREEN
            bg_color = (0, 150, 0)
        elif rarity == "epic":
            color = PURPLE
            bg_color = (100, 0, 100)
        else:
            color = GOLD
            bg_color = (180, 140, 0)

        # Dessiner la popup
        popup_width = 300
        popup_height = 280
        popup_x = SCREEN_WIDTH // 2 - popup_width // 2
        popup_y = SCREEN_HEIGHT // 2 - popup_height // 2

        # Fond de la popup avec bordure coloree
        pygame.draw.rect(screen, bg_color, (popup_x - 5, popup_y - 5, popup_width + 10, popup_height + 10), border_radius=15)
        pygame.draw.rect(screen, WHITE, (popup_x, popup_y, popup_width, popup_height), border_radius=10)

        # Titre
        title_text = self.font.render("ARTEFACT TROUVE!", True, bg_color)
        title_x = popup_x + popup_width // 2 - title_text.get_width() // 2
        screen.blit(title_text, (title_x, popup_y + 15))

        # Image de l'artefact au centre
        if self.artifact_images[rarity]:
            img_x = popup_x + popup_width // 2 - 75
            img_y = popup_y + 60
            screen.blit(self.artifact_images[rarity], (img_x, img_y))

        # Nom de l'artefact
        name_text = self.small_font.render(name, True, BLACK)
        name_x = popup_x + popup_width // 2 - name_text.get_width() // 2
        screen.blit(name_text, (name_x, popup_y + 220))

        # Gain de pieces
        coins_text = self.font.render(f"+{coins}", True, YELLOW)
        coins_x = popup_x + popup_width // 2 - coins_text.get_width() // 2
        screen.blit(coins_text, (coins_x, popup_y + 245))
        if self.coin_image:
            screen.blit(self.coin_image, (coins_x + coins_text.get_width() + 5, popup_y + 248))

    def draw_help_text(self, screen):
        """Dessiner les instructions en bas"""
        help_text = self.small_font.render("I: Inventaire | P: Shop", True, WHITE)
        screen.blit(help_text, (10, SCREEN_HEIGHT - 90))

    def draw_inventory(self, screen, player):
        """Dessiner l'inventaire"""
        # Fond semi-transparent
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        # Titre
        title = self.font.render("INVENTAIRE", True, YELLOW)
        screen.blit(title, (SCREEN_WIDTH // 2 - 100, 30))

        # Liste des artefacts
        y = 100
        rarity_counts = {"common": 0, "rare": 0, "epic": 0, "legendary": 0}

        for item in player.inventory:
            rarity_counts[item["rarity"]] += 1

        # Afficher les collections
        text = self.small_font.render(f"Commun: {rarity_counts['common']}", True, WHITE)
        screen.blit(text, (50, y))
        y += 40

        text = self.small_font.render(f"Rare: {rarity_counts['rare']}", True, GREEN)
        screen.blit(text, (50, y))
        y += 40

        text = self.small_font.render(f"Epic: {rarity_counts['epic']}", True, PURPLE)
        screen.blit(text, (50, y))
        y += 40

        text = self.small_font.render(f"Legendaire: {rarity_counts['legendary']}", True, GOLD)
        screen.blit(text, (50, y))
        y += 60

        # Liste detaillee
        if len(player.inventory) > 0:
            text = self.small_font.render("Derniers artefacts trouves:", True, WHITE)
            screen.blit(text, (50, y))
            y += 30

            for item in player.inventory[-10:]:
                color = WHITE
                if item["rarity"] == "rare":
                    color = GREEN
                elif item["rarity"] == "epic":
                    color = PURPLE
                elif item["rarity"] == "legendary":
                    color = GOLD

                text = self.small_font.render(f"- {item['name']}", True, color)
                screen.blit(text, (70, y))
                y += 25

        # Instructions
        text = self.small_font.render("Appuyez sur I pour fermer", True, YELLOW)
        screen.blit(text, (SCREEN_WIDTH // 2 - 130, SCREEN_HEIGHT - 50))

    def draw_shop(self, screen, player):
        """Dessiner le shop"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        # Titre
        title = self.font.render("SHOP", True, YELLOW)
        screen.blit(title, (SCREEN_WIDTH // 2 - 50, 30))

        # Epees disponibles
        y = 120
        swords = [
            ("Epee en Bois", "wood", 0),
            ("Epee en Fer", "iron", 50),
            ("Epee en Or", "gold", 150),
            ("Epee en Diamant", "diamond", 300)
        ]

        for i, (name, sword_type, price) in enumerate(swords):
            color = WHITE
            if player.sword == sword_type:
                color = GREEN
                text = self.small_font.render(f"{name} - POSSEDE", True, color)
            else:
                text = self.small_font.render(f"{name} - {price} pieces (Touche {i+1})", True, color)

            screen.blit(text, (150, y))
            y += 50

        # Instructions
        text = self.small_font.render("Appuyez sur P pour fermer", True, YELLOW)
        screen.blit(text, (SCREEN_WIDTH // 2 - 130, SCREEN_HEIGHT - 50))

    def draw_death_menu(self, screen, player, best_coins=0, best_artifacts=0):
        """Dessiner le menu de mort"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(220)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))

        # Titre
        title = self.font.render("VOUS ETES MORT!", True, RED)
        screen.blit(title, (SCREEN_WIDTH // 2 - 150, 150))

        # Stats actuelles
        stats1 = self.small_font.render(f"Pieces collectees: {player.coins}", True, YELLOW)
        screen.blit(stats1, (SCREEN_WIDTH // 2 - 120, 220))

        stats2 = self.small_font.render(f"Artefacts trouves: {len(player.inventory)}", True, YELLOW)
        screen.blit(stats2, (SCREEN_WIDTH // 2 - 130, 250))

        # Meilleurs scores
        best_title = self.small_font.render("--- MEILLEURS SCORES ---", True, WHITE)
        screen.blit(best_title, (SCREEN_WIDTH // 2 - 130, 300))

        best1 = self.small_font.render(f"Record pieces: {best_coins}", True, GOLD)
        screen.blit(best1, (SCREEN_WIDTH // 2 - 100, 330))

        best2 = self.small_font.render(f"Record artefacts: {best_artifacts}", True, GOLD)
        screen.blit(best2, (SCREEN_WIDTH // 2 - 120, 360))

        # Instructions
        restart_text = self.small_font.render("Appuyez sur R pour recommencer", True, GREEN)
        screen.blit(restart_text, (SCREEN_WIDTH // 2 - 170, 420))

        quit_text = self.small_font.render("Appuyez sur Q pour quitter", True, WHITE)
        screen.blit(quit_text, (SCREEN_WIDTH // 2 - 150, 450))
