import pygame
import os
from .paddle import Paddle
from .ball import Ball

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height, winning_score=5):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100
        self.winning_score = winning_score

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)

        # Initialize mixer and load sounds
        pygame.mixer.init()
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.sounds = {
            "paddle_hit": pygame.mixer.Sound(os.path.join(BASE_DIR, "sounds", "tennis-ball-hit-386155.mp3")),
            "wall_bounce": pygame.mixer.Sound(os.path.join(BASE_DIR, "sounds", "bouncing-ball-104033.mp3")),
            "score": pygame.mixer.Sound(os.path.join(BASE_DIR, "sounds", "short-success-sound-glockenspiel-treasure-video-game-6346.mp3")),
        }

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-self.player.speed, self.height)
        if keys[pygame.K_s]:
            self.player.move(self.player.speed, self.height)

    def update(self):
        prev_vel_x = self.ball.velocity_x
        prev_vel_y = self.ball.velocity_y

        # Move ball and check collisions
        self.ball.move(steps=2)
        self.ball.check_collision(self.player, self.ai)

        # Play collision sounds
        if prev_vel_x != self.ball.velocity_x:
            self.sounds["paddle_hit"].play()
        if prev_vel_y != self.ball.velocity_y:
            self.sounds["wall_bounce"].play()

        # Score checking
        if self.ball.x <= 0:
            self.ai_score += 1
            self.sounds["score"].play()
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.sounds["score"].play()
            self.ball.reset()

        # AI paddle movement
        self.ai.auto_track(self.ball, self.height)

    def render(self, screen):
        # Draw paddles and ball
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

        # Draw scores
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4, 20))
        screen.blit(ai_text, (self.width*3//4, 20))

    def check_winner(self):
        """Return winner text or None if no one yet."""
        if self.player_score >= self.winning_score:
            return "Player Wins!"
        elif self.ai_score >= self.winning_score:
            return "AI Wins!"
        return None

    def reset_game(self, winning_score=None):
        """Reset scores and ball position for replay."""
        if winning_score:
            self.winning_score = winning_score
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
