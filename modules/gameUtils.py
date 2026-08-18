import pygame

# Button class to handle buttons for menu options
class Button():
    def __init__(self, pos, text, font, color, hoveringColor):
        self.xPos = pos[0]  # X position of the button
        self.yPos = pos[1]  # Y position of the button
        self.font = font
        self.baseColor, self.hoveringColor = color, hoveringColor
        self.inputText = text
        # Render the text with the default base color
        self.text = self.font.render(self.inputText, True, self.baseColor)
        # Get the rectangle for positioning the text in the button
        self.textRect = self.text.get_rect(center=(self.xPos, self.yPos))

    def update(self, screen):
        # Draw the button text onto the screen at its position
        screen.blit(self.text, self.textRect)

    def checkForInput(self, position):
        # Check if the mouse position is within the bounds of the button text
        if position[0] in range(self.textRect.left, self.textRect.right) and position[1] in range(self.textRect.top, self.textRect.bottom):
            return True
        return False

    def changeColor(self, position):
        # Change the button text color when the mouse hovers over it
        if position[0] in range(self.textRect.left, self.textRect.right) and position[1] in range(self.textRect.top, self.textRect.bottom):
            # Set text color to the hovering color
            self.text = self.font.render(self.inputText, True, self.hoveringColor)
        else:
            # Set text color back to the base color when the mouse is not hovering
            self.text = self.font.render(self.inputText, True, self.baseColor)

# Drawing game score to screen
def drawScore(screen, score, screenWidth, screenHeight, placement):
    # Render the score text
    SCORE_FONT = pygame.font.Font(None, 36)
    scoreSurface = SCORE_FONT.render(f"SCORE: {score}", True, "Black")
    # Get the width and height of the score text
    textWidth = scoreSurface.get_width()
    textHeight = scoreSurface.get_height()
    if placement == "Left":
        # Calculate the position the score to the top left
        xPos, yPos = 10, 10
    elif placement == "Middle":
        # Calculate the position to center the score
        xPos = (screenWidth - textWidth) // 2
        yPos = (screenHeight - textHeight) // 12
    # Draw the score text on the screen
    screen.blit(scoreSurface, (xPos, yPos))

# Drawing high score to screen
def drawHighScore(screen, score, screenWidth):
    # Render the score text
    SCORE_FONT = pygame.font.Font(None, 24)
    scoreSurface = SCORE_FONT.render(f"BEST: {score}", True, "Black")
    # Get the width and height of the score text
    textWidth = scoreSurface.get_width()
    xPos = (screenWidth - textWidth - 10)
    yPos = 10
    # Draw the score text on the screen
    screen.blit(scoreSurface, (xPos, yPos))

# Loading the game assets
def loadAssets(screenWidth, screenHeight):
    # Load all player/enemy/collectible images for different states
    # Game 1
    gameOneBackground = pygame.image.load("./assets/sprites/gamebackground.jpg")
    gameOneBackground = pygame.transform.scale(gameOneBackground, (screenWidth, screenHeight))
    princessIdleLeft = pygame.image.load("./assets/sprites/princess_standing.png")
    princessWalkingLeft = pygame.image.load("./assets/sprites/princess_walking.png")
    princessJumpingRight = pygame.image.load("./assets/sprites/princess_jumping.png")
    peanutIdleRight = pygame.image.load("./assets/sprites/peanut_standing.png")
    peanutWalkingRight = pygame.image.load("./assets/sprites/peanut_running.png")
    # Game 2
    gameTwoBackground = pygame.image.load("./assets/sprites/gamebackground_2.jpg")
    gameTwoBackground = pygame.transform.scale(gameTwoBackground, (screenWidth, screenHeight))
    helicopterImg = pygame.image.load("./assets/sprites/helicopter.png")
    princessFallingRight = pygame.image.load("./assets/sprites/princess_falling.png")
    peanutFlying = pygame.image.load("./assets/sprites/peanut_flying.png")

    # Flip images as needed
    princessIdleRight = pygame.transform.flip(princessIdleLeft, True, False)
    princessWalkingRight = pygame.transform.flip(princessWalkingLeft, True, False)
    princessJumpingLeft = pygame.transform.flip(princessJumpingRight, True, False)
    peanutIdleLeft = pygame.transform.flip(peanutIdleRight, True, False)
    peanutWalkingLeft = pygame.transform.flip(peanutWalkingRight, True, False)
    princessFallingLeft = pygame.transform.flip(princessFallingRight, True, False)

    # Create and store images in dictionaries
    princessImages = {
        "idleLeft": princessIdleLeft,
        "idleRight": princessIdleRight,
        "walkingLeft": princessWalkingLeft,
        "walkingRight": princessWalkingRight,
        "jumpingLeft": princessJumpingLeft,
        "jumpingRight": princessJumpingRight,
        "fallingLeft": princessFallingLeft,
        "fallingRight": princessFallingRight,
    }
    peanutImages = {
        "idleLeft": peanutIdleLeft,
        "idleRight": peanutIdleRight,
        "walkingLeft": peanutWalkingLeft,
        "walkingRight": peanutWalkingRight,
        "flying": peanutFlying,
    }
    collectibleAttributes = {
        "red": {
            "image": pygame.image.load("./assets/sprites/red_ball.png"),
            "points": 1,
            "speed": 1,
            "color": (211, 39, 46),
        },
        "orange": {
            "image": pygame.image.load("./assets/sprites/orange_ball.png"),
            "points": 2,
            "speed": 2,
            "color": (252, 107, 43),
        },
        "blue": {
            "image": pygame.image.load("./assets/sprites/blue_ball.png"),
            "points": 3,
            "speed": 3,
            "color": (6, 37, 108),
        },
        "green": {
            "image": pygame.image.load("./assets/sprites/green_ball.png"),
            "points": 5,
            "speed": 5,
            "color": (4, 132, 82),
        },
    }

    # Load sounds
    heliSound = pygame.mixer.Sound("./assets/audio/HelicopterSound.ogg")
    angryPeanut = pygame.mixer.Sound("./assets/audio/peanutAttackSound.mp3")
    jumpSound = pygame.mixer.Sound("./assets/audio/JumpSound.wav")
    jumpSound.set_volume(0.2)
    princessBarks = [
        pygame.mixer.Sound("./assets/audio/princessBark1.mp3"),
        pygame.mixer.Sound("./assets/audio/princessBark3.mp3"),
        pygame.mixer.Sound("./assets/audio/princessBark2.mp3"),
        pygame.mixer.Sound("./assets/audio/princessBark4.mp3"),
    ]

    # Return all assets as a dictionary
    return {
        "gameOneBackground": gameOneBackground,
        "gameTwoBackground": gameTwoBackground,
        "princessImages": princessImages,
        "peanutImages": peanutImages,
        "helicopterImg": helicopterImg,
        "collectibleAttributes": collectibleAttributes,
        "angryPeanut": angryPeanut,
        "jumpSound": jumpSound,
        "princessBarks": princessBarks,
        "heliSound": heliSound,
    }