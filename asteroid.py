import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, ASTEROID_VELOCITY_SCALE, LINE_WIDTH
from logger import log_event

class Asteroid(CircleShape):
  def __init__(self, x, y, radius):
    super().__init__(x, y, radius)
  
  def draw(self, screen):
    pygame.draw.circle(screen, "white",[self.position.x, self.position.y], self.radius, LINE_WIDTH)
  
  def update(self, dt):
    self.position += self.velocity * dt
  
  def split(self):
    self.kill()
    if self.radius <= ASTEROID_MIN_RADIUS:
      return
    else:
      log_event("asteroid_split")
      angle = random.uniform(20, 50)
      vector1 = self.velocity.rotate(angle)
      vector2 = self.velocity.rotate(-angle)
      asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
      a1 = Asteroid(self.position.x, self.position.y, asteroid_radius)
      a2 = Asteroid(self.position.x, self.position.y, asteroid_radius)
      a1.velocity = vector1 * ASTEROID_VELOCITY_SCALE
      a2.velocity = vector2 * ASTEROID_VELOCITY_SCALE
    
    