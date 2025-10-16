import pygame
from .paddle import Paddle
from .ball import Ball

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height, winning_score=5):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 10, 10, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)
        self.winning_score = winning_score

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        # Move ball and handle collisions
        self.ball.move(self.player, self.ai)

        # Scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.ball.reset()

        # AI paddle tracks ball
        self.ai.auto_track(self.ball, self.height)

    def render(self, screen):
        screen.fill((0, 0, 0))
        # Draw paddles and ball
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

        # Draw scores
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4, 20))
        screen.blit(ai_text, (self.width * 3//4, 20))

    def check_winner(self, screen):
        """
        Check if either player reached the winning score.
        Display winner message and return True if game should pause for replay options.
        """
        winner_text = ""
        if self.player_score >= self.winning_score:
            winner_text = "Player Wins!"
        elif self.ai_score >= self.winning_score:
            winner_text = "AI Wins!"
        else:
            return False  # No winner yet

        # Display winner
        screen.fill((0, 0, 0))
        text_surface = self.font.render(winner_text, True, WHITE)
        rect = text_surface.get_rect(center=(self.width // 2, self.height // 2 - 50))
        screen.blit(text_surface, rect)

        # Display replay options
        options_text = self.font.render("Play Again? 3 / 5 / 7 or ESC to exit", True, WHITE)
        rect2 = options_text.get_rect(center=(self.width // 2, self.height // 2 + 50))
        screen.blit(options_text, rect2)
        pygame.display.flip()
        return True

    def wait_for_replay_choice(self):
        """
        Wait for the user to press 3, 5, 7, or ESC.
        Returns the new winning_score or None if exiting.
        """
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return None
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        return 3
                    elif event.key == pygame.K_5:
                        return 5
                    elif event.key == pygame.K_7:
                        return 7
                    elif event.key == pygame.K_ESCAPE:
                        return None

    def reset_game(self, winning_score=None):
        """
        Reset the ball, scores, and optionally update winning score.
        """
        self.ball.reset()
        self.player_score = 0
        self.ai_score = 0
        if winning_score:
            self.winning_score = winning_score
