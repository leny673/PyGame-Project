# A18 - Build a Game
import sys
from modules.gameUtils import *
from modules.player import *
from modules.enemy import gameOneEnemy
from modules.collectibles import *
from modules.gameOver import gameOver
from modules.highScore import *

# Define constants
SCREEN_WIDTH = 700
SCREEN_HEIGHT = 400
GRAVITY = 0.5
JUMP_STRENGTH = -11.5
GROUND_LEVEL = SCREEN_HEIGHT - 60
SCORE = 0
HIGH_SCORE_DATA = None
HIGH_SCORE = 0

# Initialize pygame before loading assets
pygame.init()
GAME_ONE_ASSETS = loadAssets(SCREEN_WIDTH, SCREEN_HEIGHT)
# Set up the clock for a decent framerate
clock = pygame.time.Clock()

def playBallFrenzyGame():
    global SCORE, HIGH_SCORE
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # Create a custom event for adding a new collectible
    ADDCOLLECTIBLE = pygame.USEREVENT + 1
    pygame.time.set_timer(ADDCOLLECTIBLE, 1000)

    player = gameOnePlayer(SCREEN_WIDTH, GROUND_LEVEL, GAME_ONE_ASSETS)
    enemy = gameOneEnemy(SCREEN_WIDTH, GROUND_LEVEL, GAME_ONE_ASSETS, SCORE)
    collectibles = pygame.sprite.Group()
    points = pygame.sprite.Group()
    all_sprites = pygame.sprite.Group(player, enemy)

    running = True
    while running:
        # for loop through the event queue
        for event in pygame.event.get():
            # Check for KEYDOWN event
            if event.type == KEYDOWN:
                # If the Esc key is pressed, then exit the main loop
                if event.key == K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                # If the B key is pressed, then play a random bark sound
                if event.key == K_b:
                    barkSound = random.choice(GAME_ONE_ASSETS["princessBarks"])
                    barkSound.play()
            # Check for QUIT event. If QUIT, then set running to false.
            elif event.type == QUIT:
                pygame.quit()
                sys.exit()
            # Add a new collectible?
            elif event.type == ADDCOLLECTIBLE:
                # Create the new enemy and add it to sprite groups
                new_collectible = Collectible(GAME_ONE_ASSETS["collectibleAttributes"], SCREEN_WIDTH, SCREEN_HEIGHT, GROUND_LEVEL, SCORE, 1)
                collectibles.add(new_collectible)
                all_sprites.add(new_collectible)

        # Update entities
        keys = pygame.key.get_pressed()
        player.update(keys, SCREEN_WIDTH, SCREEN_HEIGHT, GRAVITY, JUMP_STRENGTH, GROUND_LEVEL, GAME_ONE_ASSETS)
        enemy.update(SCREEN_WIDTH, GAME_ONE_ASSETS, SCORE)
        collectibles.update(1)
        points.update()

        # Set background to an image
        screen.blit(GAME_ONE_ASSETS["gameOneBackground"], (0, 0))
        drawScore(screen, SCORE, SCREEN_WIDTH, SCREEN_HEIGHT, "Middle")  # Draw score
        drawHighScore(screen, HIGH_SCORE, SCREEN_WIDTH)   # Draw high score
        # Draw all sprites
        for entity in all_sprites:
            screen.blit(entity.surf, entity.rect)

        # Check if enemy collided with the player
        if pygame.sprite.collide_mask(player, enemy):
            running = False
            GAME_ONE_ASSETS["angryPeanut"].play()

            # Update HIGH_SCORE if the current SCORE is higher
            if SCORE > HIGH_SCORE:
                HIGH_SCORE = SCORE
                HIGH_SCORE_DATA["gameOne"] = HIGH_SCORE
                saveData(HIGH_SCORE_DATA)

            SCORE = gameOver(screen, SCREEN_WIDTH, SCREEN_HEIGHT, 1, GAME_ONE_ASSETS)

        # Check for collectible collision with player
        for collectible in pygame.sprite.spritecollide(player, collectibles, True):
            # Use the points attribute to add the correct points to score
            SCORE += collectible.points
            pointsEarned = PointDisplay(collectible.points, player.rect.center, collectible.color)
            points.add(pointsEarned)
        # Draw the point earned texts
        for point_display in points:
            point_display.draw(screen)

        # Update the display
        pygame.display.flip()

        # Ensure program maintains a rate of 30 frames per second
        clock.tick(60)

# Main menu function
def gameOneMainMenu():
    global HIGH_SCORE_DATA, HIGH_SCORE
    HIGH_SCORE_DATA = loadData()
    HIGH_SCORE = HIGH_SCORE_DATA["gameOne"]
    print(HIGH_SCORE_DATA)
    # Set up game screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Princess's Ball Frenzy")

    # Load and play background music
    pygame.mixer.music.load("./assets/audio/JumpAndRunTropicalMix.ogg")
    pygame.mixer.music.play(-1)
    pygame.mixer.music.set_volume(0.2)

    # Infinite loop to keep the main menu active
    mainMenuFlag = True
    while mainMenuFlag:
        # Draw the background image
        screen.blit(GAME_ONE_ASSETS["gameOneBackground"], (0, 0))
        # Get the current position of the mouse cursor
        mousePos = pygame.mouse.get_pos()

        # Create and style the "MAIN MENU" text
        mainMenuFont = pygame.font.Font(None, 50)
        mainMenuFont.set_italic(True)
        menuText = mainMenuFont.render("Princess's Ball Frenzy", True, "Black")
        menuX = SCREEN_WIDTH // 2
        menuY = (SCREEN_HEIGHT // 2) - 70
        menuRec = menuText.get_rect(center=(menuX, menuY))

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

        # Render the "MAIN MENU" text onto the screen
        screen.blit(menuText, menuRec)

        # Handle button interactions
        for button in [playButton, returnButton]:
            button.changeColor(mousePos)  # Change button color when hovered
            button.update(screen)  # Render the button on the screen

        # Process events like mouse clicks and key presses
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:  # Check for mouse click
                if playButton.checkForInput(mousePos):  # If "PLAY" button is clicked
                    playBallFrenzyGame()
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