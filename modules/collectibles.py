import pygame, random

# Define the collectible object by extending pygame.sprite.Sprite
# The surface you draw on the screen is now an attribute of 'collectible'
class Collectible(pygame.sprite.Sprite):
    def __init__(self, collectibleAttributes, SCREEN_WIDTH, SCREEN_HEIGHT, GROUND_LEVEL, score, game):
        super(Collectible, self).__init__()
        # Choose a random ball with weighted rarity
        self.color = random.choices(
            list(collectibleAttributes.keys()),
            weights=[50, 30, 15, 5],
            k=1
        )[0]
        self.surf = collectibleAttributes[self.color]["image"]
        self.points = collectibleAttributes[self.color]["points"]
        # If game one,  spawn collectibles between the player's standing level or jumping level
        self.speed = collectibleAttributes[self.color]["speed"] + score // 15
        if game == 1:
            maxHeight = GROUND_LEVEL - 100
            minHeight = GROUND_LEVEL - 20
            self.rect = self.surf.get_rect(
                center=(
                    random.randint(SCREEN_WIDTH + 10, SCREEN_WIDTH + 50),  # Offscreen spawn
                    random.choice([minHeight, maxHeight])  # Random vertical spawn
                )
            )
        # If game two, set initial position at the bottom of the screen
        elif game == 2:
            self.speed = collectibleAttributes[self.color]["speed"] + score // 125
            self.rect = self.surf.get_rect(
                center=(random.randint(0, SCREEN_WIDTH), SCREEN_HEIGHT)
            )

    # Move the sprite based on speed
    def update(self, game):
        # If game one, collectibles will move right to left
        if game == 1:
            self.rect.move_ip(-self.speed, 0)
            if self.rect.right < 0:
                self.kill()
        # If game two, collectibles will move from bottom to top
        elif game == 2:
            self.rect.move_ip(0, -self.speed)
            if self.rect.bottom < 0:
                self.kill()

# PointDisplay class to handle the "points earned" text
class PointDisplay(pygame.sprite.Sprite):
    def __init__(self, points, position, color):
        super(PointDisplay, self).__init__()
        # Render the text that shows the points earned, with a specified color
        POINT_FONT = pygame.font.Font(None, 24)
        self.text = POINT_FONT.render(f"+{points}", True, color)
        # Get the rectangle for positioning the text at the given position
        self.rect = self.text.get_rect(center=position)
        # Set how long the text should remain on the screen
        self.lifeTime = 1500
        self.createTime = pygame.time.get_ticks()

    def update(self):
        # Check if the lifetime has expired, if so, remove the text
        if pygame.time.get_ticks() - self.createTime > self.lifeTime:
            self.kill()

    def draw(self, surface):
        surface.blit(self.text, self.rect)

# Change collectible settings for game two
def collectiblesForGameTwo(collectibleAttributes, SCREEN_WIDTH, SCREEN_HEIGHT, GROUND_LEVEL, score, game):
    # Update collectible attributes for game two
    collectibleAttributes["red"]["points"] = 10
    collectibleAttributes["red"]["speed"] = 2
    collectibleAttributes["orange"]["points"] = 20
    collectibleAttributes["orange"]["speed"] = 3
    collectibleAttributes["blue"]["points"] = 30
    collectibleAttributes["blue"]["speed"] = 4
    collectibleAttributes["green"]["points"] = 50
    collectibleAttributes["green"]["speed"] = 6
    # Create collectible for game two
    collectible = Collectible(collectibleAttributes, SCREEN_WIDTH, SCREEN_HEIGHT, GROUND_LEVEL, score, game)
    # Return the collectible
    return collectible