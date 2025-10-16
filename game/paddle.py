import pygame

class Paddle:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def move(self, dy, screen_height):
        self.y += dy
        # Keep paddle on screen
        if self.y < 0:
            self.y = 0
        elif self.y + self.height > screen_height:
            self.y = screen_height - self.height

    def auto_track(self, ball, screen_height):
        # Simple AI: move paddle towards ball
        if ball.y + ball.height / 2 > self.y + self.height / 2:
            self.move(5, screen_height)
        elif ball.y + ball.height / 2 < self.y + self.height / 2:
            self.move(-5, screen_height)

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
