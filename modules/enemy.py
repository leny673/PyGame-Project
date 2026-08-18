import pygame, random

# Define the enemy object by extending pygame.sprite.Sprite
# The surface you draw on the screen is now an attribute of 'enemy'
class gameOneEnemy(pygame.sprite.Sprite):
    def __init__(self, SCREEN_WIDTH, GROUND_LEVEL, ASSETS, score):
        super(gameOneEnemy, self).__init__()
        # Set initial image
        self.surf = ASSETS["peanutImages"]["idleLeft"]
        self.rect = self.surf.get_rect()
        self.rect.top = GROUND_LEVEL - self.rect.height + 4
        self.rect.left = SCREEN_WIDTH - self.rect.width - 5
        self.mask = pygame.mask.from_surface(self.surf)
        # Movement attributes
        self.direction = "Left"
        self.isWaiting = True
        self.speed = 2 + score // 15
        self.waitStartTime = 0
        self.waitTime = 3000

    def update(self, SCREEN_WIDTH, ASSETS, score):
        # Adjust the wait time based on score
        # The higher the score, the shorter the wait time will be
        self.waitTime = max(1000, self.waitTime - (score // 30))
        # Check if enemy is in the waiting state
        if self.isWaiting:
            currentTime = pygame.time.get_ticks()
            if currentTime - self.waitStartTime >= self.waitTime:
                self.isWaiting = False
            else:
                # During the wait, lock position and show idle sprite
                if self.direction == "Left":
                    self.surf = ASSETS["peanutImages"]["idleLeft"]
                else:
                    self.surf = ASSETS["peanutImages"]["idleRight"]
                return
        # Move the enemy
        if self.direction == "Left":
            self.rect.x -= self.speed
            self.surf = ASSETS["peanutImages"]["walkingLeft"]
        else:
            self.rect.x += self.speed
            self.surf = ASSETS["peanutImages"]["walkingRight"]
        # Check for screen edges and change enemy direction
        if self.rect.left <= 5:
            self.rect.left = 5
            self.direction = "Right"
            self.isWaiting = True
            self.waitStartTime = pygame.time.get_ticks()
            # Increase speed when reaching the edge
            self.speed = 2 + score // 15
        elif self.rect.right >= SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
            self.direction = "Left"
            self.isWaiting = True
            self.waitStartTime = pygame.time.get_ticks()
            # Increase speed when reaching the edge
            self.speed = 2 + score // 15

# Enemy class
class gameTwoEnemy(pygame.sprite.Sprite):
    def __init__(self, SCREEN_WIDTH, SCREEN_HEIGHT, ASSETS, SCORE):
        super().__init__()
        # Set initial image
        self.surf = ASSETS["peanutImages"]["flying"]
        # Set initial position at the bottom of the screen
        self.rect = self.surf.get_rect(
            center=(random.randint(0, SCREEN_WIDTH), SCREEN_HEIGHT)
        )
        self.speed = 3 + SCORE // 95
        self.mask = pygame.mask.from_surface(self.surf)

    def update(self):
        # Move the obstacle upwards
        self.rect.move_ip(0, -self.speed)
        # Remove the obstacle when it goes off the screen (top of the screen)
        if self.rect.bottom < 0:
            self.kill()