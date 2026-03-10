import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        # 1. Destruction immédiate de l'astéroïde actuel
        self.kill()

        # 2. Si c'est un petit, on s'arrête là
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        # 3. Préparation de la division
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50)

        # Création des nouveaux vecteurs de vitesse
        vel_1 = self.velocity.rotate(random_angle)
        vel_2 = self.velocity.rotate(-random_angle)

        # Calcul du nouveau rayon
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # 4. Création des deux nouveaux astéroïdes
        asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)

        # 5. Assignation des vitesses (accélérées de 20%)
        asteroid_1.velocity = vel_1 * 1.2
        asteroid_2.velocity = vel_2 * 1.2
