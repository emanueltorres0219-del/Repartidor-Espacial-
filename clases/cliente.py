import pygame, random, math
from config import *


def _dibujar_estacion(superficie, tamaño):
    """Estación espacial pequeña con paneles solares."""
    s = tamaño
    cx, cy = s // 2, s // 2

    # Cuerpo central hexagonal
    puntos = []
    for i in range(6):
        angulo = math.pi / 3 * i - math.pi / 6
        px = cx + math.cos(angulo) * (s // 3)
        py = cy + math.sin(angulo) * (s // 3)
        puntos.append((px, py))
    pygame.draw.polygon(superficie, (0, 200, 120), puntos)
    pygame.draw.polygon(superficie, (100, 255, 180), puntos, 1)

    # Paneles solares (izq y der)
    pygame.draw.rect(superficie, (0, 160, 255),
                     (2, cy - 3, s // 4, 6))
    pygame.draw.rect(superficie, (0, 160, 255),
                     (s - s // 4 - 2, cy - 3, s // 4, 6))

    # Luz central pulsante (se dibuja estática, el pulso va en update)
    pygame.draw.circle(superficie, (180, 255, 220), (cx, cy), s // 8)


class Cliente(pygame.sprite.Sprite):
    TAMAÑO = 30

    def __init__(self):
        super().__init__()
        self._base = pygame.Surface((self.TAMAÑO, self.TAMAÑO), pygame.SRCALPHA)
        _dibujar_estacion(self._base, self.TAMAÑO)

        self.image = self._base.copy()
        self.rect = self.image.get_rect(
            center=(random.randint(50, ANCHO - 50), random.randint(50, ALTO - 50))
        )
        self._tick = random.uniform(0, math.pi * 2)
        self._angulo = 0.0

    def update(self):
        """Rotación lenta de la estación."""
        self._tick += 0.03
        self._angulo += 0.4
        centro = self.rect.center
        self.image = pygame.transform.rotate(self._base, self._angulo)
        self.rect = self.image.get_rect(center=centro)
        self.rect.inflate_ip(-20, -20)