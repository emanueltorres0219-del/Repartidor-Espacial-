import pygame, random, math
from config import *

def _dibujar_poder(superficie, tamaño, tipo):
    s = tamaño
    cx, cy = s // 2, s // 2

    if tipo == "turbo":
        pygame.draw.polygon(superficie, (255, 200, 0), [
            (cx - s//4, cy + s//4),
            (cx, cy - s//4),
            (cx + s//4, cy + s//4)
        ])

    elif tipo == "invisible":
        pygame.draw.ellipse(superficie, (150, 150, 255), (5, cy - 6, s - 10, 12), 2)

    elif tipo == "iman":
        pygame.draw.arc(superficie, (255, 0, 0), (5, 5, s - 10, s - 10), math.pi, 2 * math.pi, 4)

    elif tipo == "escudo":
        pygame.draw.polygon(superficie, (0, 200, 255), [
            (cx, 5), (s - 5, cy - 5), (s - 10, s - 5), (10, s - 5), (5, cy - 5)
        ])


class Poder(pygame.sprite.Sprite):
    TAMAÑO = 30

    def __init__(self, tipo, x, y):
        super().__init__()
        self.tipo = tipo

        self._base = pygame.Surface((self.TAMAÑO, self.TAMAÑO), pygame.SRCALPHA)
        _dibujar_poder(self._base, self.TAMAÑO, tipo)

        self.image = self._base.copy()
        self.rect = self.image.get_rect(center=(x, y))

        self._centro = self.rect.center
        self._tick = random.uniform(0, math.pi * 2)

    def update(self):
        self._tick += 0.05
        offset_y = math.sin(self._tick) * 3

        self.image = pygame.transform.rotate(self._base, pygame.time.get_ticks() * 0.05)
        self.rect = self.image.get_rect(center=(self._centro[0], self._centro[1] + offset_y))


def generar_poder(jugador):
    tipos = ["turbo", "invisible", "iman", "escudo"]

    while True:
        x, y = random.randint(50, ANCHO - 50), random.randint(50, ALTO - 50)
        if math.dist((x, y), jugador.rect.center) > 150:
            return Poder(random.choice(tipos), x, y)