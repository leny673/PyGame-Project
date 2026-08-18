import pygame, sys

# Game over menu function
def gameOver(screen, SCREEN_WIDTH, SCREEN_HEIGHT, game, ASSETS):
    # Create font for displaying text
    mainFont = pygame.font.Font(None, 74)
    smallFont = pygame.font.Font(None, 36)
    mainFont.set_bold(True)
    # Create text surfaces
    gameOverTxt = mainFont.render("GAME OVER", True, (255, 0, 0))
    restartTxt = smallFont.render("Press R to Return to Menu", True, "Black")
    if game == 1:
        # Get the position to center the text
        gameOverRect = gameOverTxt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        restartRect = restartTxt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        # Blit the text to the screen
        screen.blit(gameOverTxt, gameOverRect)
        screen.blit(restartTxt, restartRect)
    else:
        screen.blit(gameOverTxt, (SCREEN_WIDTH // 2 - gameOverTxt.get_width() // 2, 180))
        screen.blit(restartTxt, (SCREEN_WIDTH // 2 - restartTxt.get_width() // 2, 260))

    # Update the display
    pygame.display.flip()
    # Wait for user input to restart or quit
    waitingInput = True
    while waitingInput:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return 0
                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()