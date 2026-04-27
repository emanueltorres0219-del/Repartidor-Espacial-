import pygame, random, math
from config import *


def _dibujar_roca(superficie, tamaño, semilla):
    """Roca espacial irregular, forma determinista por semilla."""
    cx, cy = tamaño // 2, tamaño // 2
    r = tamaño // 2 - 2
    lados = random.randint(6, 9)
    puntos = []
    random.seed(semilla)
    for i in range(lados):
        angulo = (2 * math.pi / lados) * i
        radio = r * random.uniform(0.55, 0.95)
        puntos.append((cx + math.cos(angulo) * radio,
                       cy + math.sin(angulo) * radio))
    random.seed()

    # Roca oscura con borde grisáceo
    pygame.draw.polygon(superficie, (70, 65, 80), puntos)
    pygame.draw.polygon(superficie, (130, 120, 140), puntos, 1)

    # Cráteres
    random.seed(semilla + 1)
    for _ in range(2):
        px = cx + random.randint(-r // 3, r // 3)
        py = cy + random.randint(-r // 3, r // 3)
        rr = random.randint(2, 5)
        pygame.draw.circle(superficie, (50, 45, 60), (px, py), rr)
    random.seed()


class Obstaculo(pygame.sprite.Sprite):
    TAMAÑO = 32

    def __init__(self, jugador):
        super().__init__()
        self._semilla = random.randint(1, 9999)
        self._angulo = random.uniform(0, 360)
        self._vel_rot = random.uniform(-0.6, 0.6)

        self._base = pygame.Surface((self.TAMAÑO, self.TAMAÑO), pygame.SRCALPHA)
        _dibujar_roca(self._base, self.TAMAÑO, self._semilla)

        self.image = self._base.copy()

        # Spawn sin colisionar con jugador
        while True:
            self.rect = self.image.get_rect(
                center=(random.randint(50, ANCHO - 50),
                        random.randint(50, ALTO - 50))
            )
            if not self.rect.colliderect(jugador.rect):
                break

    def update(self):
        """Rotación lenta de la roca."""
        self._angulo += self._vel_rot
        centro = self.rect.center
        self.image = pygame.transform.rotate(self._base, self._angulo)
        self.rect = self.image.get_rect(center=centro)
        self.rect.inflate_ip(-20, -20)
