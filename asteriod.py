import random
import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float):
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(
            screen, "white", self.position, self.radius, width=LINE_WIDTH
        )

    def update(self, dt: float):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        rn = random.uniform(20, 50)
        velocity_vector_1 = self.velocity.rotate(rn)
        velocity_vector_2 = self.velocity.rotate(-rn)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        ast1 = Asteroid(x=self.position.x, y=self.position.y, radius=new_radius)
        ast1.velocity = velocity_vector_1 * 1.2
        ast2 = Asteroid(x=self.position.x, y=self.position.y, radius=new_radius)
        ast2.velocity = velocity_vector_2 * 1.2
