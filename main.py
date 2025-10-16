import pygame
from game.game_engine import GameEngine

# Screen settings
WIDTH, HEIGHT = 800, 600
FPS = 60

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong")
clock = pygame.time.Clock()

# Initialize game engine
engine = GameEngine(WIDTH, HEIGHT, winning_score=5)

running = True
game_over = False
winner_text = ""
replay_options = ["3", "5", "7", "ESC"]

while running:
    screen.fill((0, 0, 0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        engine.handle_input()
        engine.update()
        engine.render(screen)

        # Check winner
        winner = engine.check_winner()
        if winner:
            winner_text = winner
            game_over = True
            pygame.time.delay(500)
    else:
        # Display winner
        font = pygame.font.SysFont("Arial", 60)
        text_surface = font.render(winner_text, True, (255, 255, 255))
        screen.blit(text_surface, (WIDTH//2 - text_surface.get_width()//2, HEIGHT//2 - 50))

        # Display replay options
        font_small = pygame.font.SysFont("Arial", 30)
        option_text = font_small.render("Press 3, 5, 7 for Best of, ESC to Exit", True, (255, 255, 255))
        screen.blit(option_text, (WIDTH//2 - option_text.get_width()//2, HEIGHT//2 + 50))

        keys = pygame.key.get_pressed()
        if keys[pygame.K_3]:
            engine.reset_game(3)
            game_over = False
        elif keys[pygame.K_5]:
            engine.reset_game(5)
            game_over = False
        elif keys[pygame.K_7]:
            engine.reset_game(7)
            game_over = False
        elif keys[pygame.K_ESCAPE]:
            running = False

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
