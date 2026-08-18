# A18 - Build a Game
from gameOne import *
from gameTwo import *
from modules.gameUtils import *

# Constants
SCREEN_WIDTH, SCREEN_HEIGHT = 700, 500

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Main Menu")
clock = pygame.time.Clock()

def mainMenu():
    mainFont = pygame.font.Font(None, 74)
    font = pygame.font.Font(None, 54)
    # Create text surfaces
    mainMenuTxt = mainFont.render("MAIN MENU", True, "White")
    # Get the position to center the text
    mainMenuTxtRect = mainMenuTxt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 6))

    buttons = [
        Button((SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2.9), "Play Princess's Ball Frenzy", font, "White", "Green"),
        Button((SCREEN_WIDTH // 2, SCREEN_HEIGHT // 1.9), "Play Skyfall Fetch", font, "White", "Green"),
        Button((SCREEN_WIDTH // 2, SCREEN_HEIGHT // 1.4), "Quit", font, "White", "Red")
    ]

    while True:
        screen.fill((0, 0, 0))  # Background color
        mousePos = pygame.mouse.get_pos()

        # Blit the main menu text to the screen
        screen.blit(mainMenuTxt, mainMenuTxtRect)
        for button in buttons:
            button.changeColor(mousePos)  # Change button color when hovered
            button.update(screen)  # Render the button on the screen

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if buttons[0].checkForInput(mousePos):
                    pygame.mixer.music.stop()
                    gameOneMainMenu()
                elif buttons[1].checkForInput(mousePos):
                    pygame.mixer.music.stop()
                    gameTwoMainMenu()
                elif buttons[2].checkForInput(mousePos):
                    pygame.quit()
                    sys.exit()

        # Update the display to reflect any changes
        pygame.display.update()

# Load and play background music
pygame.mixer.music.load("./assets/audio/JumpAndRun8Bit.ogg")
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.2)

mainMenu()