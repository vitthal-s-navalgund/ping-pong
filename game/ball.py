import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height

        # Ball velocity
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

    def move(self, player, ai, steps=2):
        """
        Move the ball with optional sub-steps for accurate collision detection,
        then check for paddle collisions.
        """
        for _ in range(steps):
            self.x += self.velocity_x / steps
            self.y += self.velocity_y / steps

            # Bounce off top/bottom walls
            if self.y <= 0:
                self.y = 0
                self.velocity_y *= -1
            elif self.y + self.height >= self.screen_height:
                self.y = self.screen_height - self.height
                self.velocity_y *= -1

        # Check collision with paddles after moving
        self.check_collision(player, ai)

    def check_collision(self, player, ai):
        # Moving left → check player paddle
        if self.velocity_x < 0:
            if self.x <= player.x + player.width <= self.x + self.width:
                if self.y + self.height >= player.y and self.y <= player.y + player.height:
                    self.x = player.x + player.width
                    self.velocity_x *= -1

        # Moving right → check AI paddle
        elif self.velocity_x > 0:
            if self.x + self.width >= ai.x and self.x <= ai.x + ai.width:
                if self.y + self.height >= ai.y and self.y <= ai.y + ai.height:
                    self.x = ai.x - self.width
                    self.velocity_x *= -1

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
