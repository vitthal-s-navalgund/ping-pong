import pygame
from game.game_engine import GameEngine

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong Game")

clock = pygame.time.Clock()
engine = GameEngine(WIDTH, HEIGHT, winning_score=5)

running = True
while running:
    clock.tick(60)  # 60 FPS

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    engine.handle_input()
    engine.update()
    engine.render(screen)

    # Check for game over
    if engine.check_winner(screen):
        # Wait for user input for replay
        choice = engine.wait_for_replay_choice()
        if choice:
            engine.reset_game(winning_score=choice)
        else:
            running = False  # Exit if ESC pressed

    pygame.display.flip()

pygame.quit()
