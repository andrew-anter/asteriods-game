import pygame
from circleshape import CircleShape
import constants


class Shot(CircleShape):
    def __init__(self, x: float, y: float):
        self.radius = constants.SHOT_RADIUS
        super().__init__(x, y, radius=self.radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            width=self.radius,
        )

    def update(self, dt: float):
        self.position += self.velocity * dt
