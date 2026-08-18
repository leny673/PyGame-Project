# A18 - Build a Game
import sys
from modules.gameUtils import *
from modules.player import *
from modules.enemy import gameTwoEnemy
from modules.collectibles import *
from modules.gameOver import gameOver
from modules.highScore import *

# Define constants
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
GRAVITY = 0.4
JUMP_STRENGTH = -5
GROUND_LEVEL = SCREEN_HEIGHT - 480
OBSTACLE_INTERVAL = 1500
PLAYER_SPEED = 5
SCORE = 0
HIGH_SCORE_DATA = None
HIGH_SCORE = 0

# Initialize pygame before loading assets
pygame.init()
GAME_TWO_ASSETS = loadAssets(SCREEN_WIDTH, SCREEN_HEIGHT)
# Set up the clock for a decent framerate
clock = pygame.time.Clock()

# Helicopter class
class Helicopter(pygame.sprite.Sprite):
    def __init__(self, start_x, start_y):
        super(Helicopter, self).__init__()
        self.surf = GAME_TWO_ASSETS["helicopterImg"]
        self.rect = self.surf.get_rect()
        self.rect.center = (start_x, start_y)
        self.velocity_y = -2

    def update(self):
        # Move the helicopter upwards
        GAME_TWO_ASSETS["heliSound"].fadeout(2500)
        self.rect.move_ip(0, self.velocity_y)
        # Remove the helicopter when it goes off-screen
        if self.rect.bottom < 0:
            self.kill()

def playSkyfallGame():
    global SCORE, HIGH_SCORE
    # Initialization
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Play helicopter sound effect
    GAME_TWO_ASSETS["heliSound"].play(-1)

    # Groups for sprites
    all_sprites = pygame.sprite.Group()
    enemies = pygame.sprite.Group()
    collectibles = pygame.sprite.Group()
    points = pygame.sprite.Group()
    player = gameTwoPlayer(SCREEN_WIDTH, GAME_TWO_ASSETS)
    helicopter = Helicopter(player.rect.left - 85, player.rect.top - 30)
    all_sprites.add(player)
    all_sprites.add(helicopter)

    # Timer for obstacle spawning
    ADDENEMY = pygame.USEREVENT + 1
    pygame.time.set_timer(ADDENEMY, OBSTACLE_INTERVAL)
    # Timer for adding a new collectible
    ADDCOLLECTIBLE = pygame.USEREVENT + 2
    pygame.time.set_timer(ADDCOLLECTIBLE, 1000)

    running = True
    gameStarted = False

    while running:
        screen.blit(GAME_TWO_ASSETS["gameTwoBackground"], (0, 0))

        # Event handling
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == KEYDOWN:
                if event.key == pygame.K_SPACE and not gameStarted:
                    gameStarted = True  # Start the game when SPACE is pressed
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                # If the B key is pressed, then play a random bark sound
                elif event.key == K_b and gameStarted:
                    barkSound = random.choice(GAME_TWO_ASSETS["princessBarks"])
                    barkSound.play()
            elif gameStarted and event.type == ADDENEMY:
                enemy = gameTwoEnemy(SCREEN_WIDTH, SCREEN_HEIGHT, GAME_TWO_ASSETS, SCORE)
                all_sprites.add(enemy)
                enemies.add(enemy)
            elif gameStarted and event.type == ADDCOLLECTIBLE:
                collectible = collectiblesForGameTwo(GAME_TWO_ASSETS["collectibleAttributes"], SCREEN_WIDTH, SCREEN_HEIGHT, GROUND_LEVEL, SCORE, 2)
                all_sprites.add(collectible)
                collectibles.add(collectible)

        # Draw all entities (even if the game hasn't started)
        for entity in all_sprites:
            screen.blit(entity.surf, entity.rect)

        if not gameStarted:
            # Display "Press ENTER to start" message
            mainFont = pygame.font.Font(None, 74)
            mainFont.set_italic(True)
            FONT = pygame.font.Font(None, 36)
            titleText = mainFont.render("Skyfall Fetch", True, "Black")
            startText = FONT.render("Press SPACE to start", True, "Black")
            screen.blit(titleText, (SCREEN_WIDTH // 2 - titleText.get_width() // 2, 180))
            screen.blit(startText, (SCREEN_WIDTH // 2 - startText.get_width() // 2, 260))
        else:
            # Display scores
            drawScore(screen, SCORE, SCREEN_WIDTH, SCREEN_HEIGHT, "Left")
            drawHighScore(screen, HIGH_SCORE, SCREEN_WIDTH)

            # Update entities and game state once the game starts
            keys = pygame.key.get_pressed()
            player.update(keys, SCREEN_WIDTH, SCREEN_HEIGHT, GRAVITY, JUMP_STRENGTH, GROUND_LEVEL, GAME_TWO_ASSETS)
            enemies.update()
            collectibles.update(2)
            points.update()
            helicopter.update()

            # Collision detection
            if pygame.sprite.spritecollideany(player, enemies):
                for enemy in enemies:
                    if pygame.sprite.collide_mask(player, enemy):
                        running = False
                        GAME_TWO_ASSETS["angryPeanut"].play()

                        # Update HIGH_SCORE if the current SCORE is higher
                        if SCORE > HIGH_SCORE:
                            HIGH_SCORE = SCORE
                            HIGH_SCORE_DATA["gameTwo"] = HIGH_SCORE
                            saveData(HIGH_SCORE_DATA)

                        SCORE = gameOver(screen, SCREEN_WIDTH, SCREEN_HEIGHT, 2, GAME_TWO_ASSETS)

            # Check for collectible collision with player
            for collectible in pygame.sprite.spritecollide(player, collectibles, True):
                # Use the points attribute to add the correct points to score
                SCORE += collectible.points
                pointsEarned = PointDisplay(collectible.points, player.rect.center, collectible.color)
                points.add(pointsEarned)
            # Draw the point earned texts
            for point_display in points:
                point_display.draw(screen)

        pygame.display.flip()
        clock.tick(30)

# Main menu function
def gameTwoMainMenu():
    global HIGH_SCORE_DATA, HIGH_SCORE
    HIGH_SCORE_DATA = loadData()
    HIGH_SCORE = HIGH_SCORE_DATA["gameTwo"]
    print(HIGH_SCORE_DATA)
    # Set up game screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Skyfall Fetch")

    # Load and play background music
    pygame.mixer.music.load("./assets/audio/FreeFall.mp3")
    pygame.mixer.music.play(-1)
    pygame.mixer.music.set_volume(0.2)

    # Infinite loop to keep the main menu active
    mainMenuFlag = True
    while mainMenuFlag:
        # Draw the background image
        screen.blit(GAME_TWO_ASSETS["gameTwoBackground"], (0, 0))
        # Get the current position of the mouse cursor
        mousePos = pygame.mouse.get_pos()

        # Create and style the game title text
        mainMenuFont = pygame.font.Font(None, 74)
        mainMenuFont.set_italic(True)
        menuText = mainMenuFont.render("Skyfall Fetch", True, "Black")
        menuX = SCREEN_WIDTH // 2
        menuY = (SCREEN_HEIGHT // 2) - 70

        # Create the "PLAY" button
        playButton = Button(
            pos=(menuX, menuY + 70),
            text="Play",
            font=pygame.font.Font(None, 45),
            color="Black",
            hoveringColor="White"
        )

        # Create the "QUIT" button
        returnButton = Button(
            pos=(menuX, menuY + 130),
            text="Return",
            font=pygame.font.Font(None, 45),
            color="Black",
            hoveringColor="White"
        )

        # Render the game title text onto the screen
        screen.blit(menuText, (SCREEN_WIDTH // 2 - menuText.get_width() // 2, 180))

        # Handle button interactions
        for button in [playButton, returnButton]:
            button.changeColor(mousePos)  # Change button color when hovered
            button.update(screen)  # Render the button on the screen

        # Process events like mouse clicks and key presses
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:  # Check for mouse click
                if playButton.checkForInput(mousePos):  # If "PLAY" button is clicked
                    playSkyfallGame()
                if returnButton.checkForInput(mousePos):  # If "RETURN" button is clicked
                    mainMenuFlag = False
                    # Load and play background music
                    pygame.mixer.music.load("./assets/audio/JumpAndRun8Bit.ogg")
                    pygame.mixer.music.play(-1)
                    pygame.mixer.music.set_volume(0.2)
                    pygame.display.set_caption("Main Menu")
                    pygame.display.set_mode((700, 500))
            elif event.type == KEYDOWN:  # Check for key press
                if event.key == K_ESCAPE:  # If the ESC key is pressed
                    pygame.quit()
                    sys.exit()
            elif event.type == QUIT:
                pygame.quit()
                sys.exit()
        # Update the display to reflect any changes
        pygame.display.update()