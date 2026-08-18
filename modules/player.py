import pygame
from pygame.locals import (
    K_UP, K_SPACE, K_w, K_LEFT, K_a, K_RIGHT, K_d,K_ESCAPE, KEYDOWN, QUIT, K_b,
)

# Define a player object by extending pygame.sprite.Sprite
# The surface drawn on the screen is now an attribute of 'player'
class gameOnePlayer(pygame.sprite.Sprite):
    def __init__(self, SCREEN_WIDTH, GROUND_LEVEL, ASSETS):
        super(gameOnePlayer, self).__init__()
        # Set initial image
        self.surf = ASSETS["princessImages"]["idleRight"]
        self.rect = self.surf.get_rect()
        self.rect.top = GROUND_LEVEL - self.rect.height
        self.rect.left = -SCREEN_WIDTH
        # Physics variables
        self.velocity_y = 0  # Vertical velocity
        self.isJumping = False  # Jumping flag
        self.isFacingRight = True # Direction flag

    # Move the sprite based on user keypresses
    def update(self, pressed_keys, SCREEN_WIDTH, SCREEN_HEIGHT, GRAVITY, JUMP_STRENGTH, GROUND_LEVEL, ASSETS):
        # Jumping logic
        if (pressed_keys[K_SPACE] or pressed_keys[K_UP] or pressed_keys[K_w]) and not self.isJumping:
            self.velocity_y = JUMP_STRENGTH
            self.isJumping = True
            ASSETS["jumpSound"].play()
            if self.isFacingRight:
                self.surf = ASSETS["princessImages"]["jumpingRight"]
                self.mask = pygame.mask.from_surface(self.surf)
            else:
                self.surf = ASSETS["princessImages"]["jumpingLeft"]
                self.mask = pygame.mask.from_surface(self.surf)

        # Horizontal movement
        if pressed_keys[K_LEFT] or pressed_keys[K_a]:
            self.rect.move_ip(-5, 0)
            # Only switch to walking if grounded
            if not self.isJumping:
                self.surf = ASSETS["princessImages"]["walkingLeft"]
                self.mask = pygame.mask.from_surface(self.surf)
            self.isFacingRight = False
        elif pressed_keys[K_RIGHT] or pressed_keys[K_d]:
            self.rect.move_ip(5, 0)
            # Only switch to walking if grounded
            if not self.isJumping:
                self.surf = ASSETS["princessImages"]["walkingRight"]
                self.mask = pygame.mask.from_surface(self.surf)
            self.isFacingRight = True
        # If not moving and grounded, switch to idle
        elif not self.isJumping:
            if self.isFacingRight:
                self.surf = ASSETS["princessImages"]["idleRight"]
                self.mask = pygame.mask.from_surface(self.surf)
            else:
                self.surf = ASSETS["princessImages"]["idleLeft"]
                self.mask = pygame.mask.from_surface(self.surf)

        # Apply gravity
        self.velocity_y += GRAVITY
        self.rect.move_ip(0, self.velocity_y)

        # Stop falling at ground level
        if self.rect.bottom >= GROUND_LEVEL:
            self.rect.bottom = GROUND_LEVEL
            self.isJumping = False
            self.velocity_y = 0

        # Keep player on the screen
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top <= 0:
            self.rect.top = 0
        if self.rect.bottom >= SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT

class gameTwoPlayer(pygame.sprite.Sprite):
    def __init__(self, SCREEN_WIDTH, ASSETS):
        super().__init__()
        # Set initial image
        self.surf = ASSETS["princessImages"]["idleRight"]
        self.rect = self.surf.get_rect()
        self.rect.top = 20
        self.rect.left = (SCREEN_WIDTH // 2) - 10
        # Physics variables
        self.velocity_y = 0
        self.isJumping = False
        self.isFacingRight = True
        self.initialJump = True

    # Move the sprite based on user keypresses
    def update(self, pressed_keys, SCREEN_WIDTH, SCREEN_HEIGHT, GRAVITY, JUMP_STRENGTH, GROUND_LEVEL, ASSETS):
        # Handle the initial jump
        if self.initialJump:
            self.velocity_y = JUMP_STRENGTH
            self.isJumping = True
            self.initialJump = False
            ASSETS["jumpSound"].play()
            self.surf = ASSETS["princessImages"]["jumpingRight"]
            self.mask = pygame.mask.from_surface(self.surf)

        # Apply gravity
        self.velocity_y += GRAVITY
        self.rect.move_ip(0, self.velocity_y)

        # Stop falling at ground level
        if self.rect.bottom >= GROUND_LEVEL:
            self.rect.bottom = GROUND_LEVEL
            self.isJumping = False
            self.velocity_y = 0

        # Horizontal movement
        if pressed_keys[K_LEFT] or pressed_keys[K_a]:
            self.rect.move_ip(-5, 0)
            if not self.isJumping:
                self.surf = ASSETS["princessImages"]["fallingLeft"]
                self.mask = pygame.mask.from_surface(self.surf)
            self.isFacingRight = False
        elif pressed_keys[K_RIGHT] or pressed_keys[K_d]:
            self.rect.move_ip(5, 0)
            if not self.isJumping:
                self.surf = ASSETS["princessImages"]["fallingRight"]
                self.mask = pygame.mask.from_surface(self.surf)
            self.isFacingRight = True
        elif not self.isJumping:
            if self.isFacingRight:
                self.surf = ASSETS["princessImages"]["fallingRight"]
                self.mask = pygame.mask.from_surface(self.surf)
            else:
                self.surf = ASSETS["princessImages"]["fallingLeft"]
                self.mask = pygame.mask.from_surface(self.surf)

        # Keep player on the screen
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        if self.rect.top <= 0:
            self.rect.top = 0
        if self.rect.bottom >= SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT