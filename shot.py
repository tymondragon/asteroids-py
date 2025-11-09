import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH

class Shot(CircleShape):
  def __init__(self, x, y, radius):
    super().__init__(x, y, radius)
  
  def draw(self, screen):
    pygame.draw.circle(screen, "white",[self.position.x, self.position.y], self.radius, LINE_WIDTH)
  
  def update(self, dt):
    self.position += self.velocity * dt
  
  def set_velocity(self, rotation, speed):
    self.velocity = pygame.Vector2(0, 1).rotate(rotation) * speed