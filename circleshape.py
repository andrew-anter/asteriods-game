from __future__ import annotations
import pygame


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x: float, y: float, radius: float):
        # we will be using this later
        if hasattr(self, "containers"):
            self.containers: pygame.sprite.Group
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity: pygame.Vector2 = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        """Draw the sprite to the screen."""
        pass

    def update(self, dt: float) -> None:
        """Update the sprite logic."""
        pass

    def collide_with(self, other: CircleShape) -> bool:
        """Check collision with another CircleShape."""
        distance: float = self.position.distance_to(other.position)
        return distance <= self.radius + other.radius
