import pygame, random, math
from config import *


def _dibujar_asteroide(superficie, tamaño, color):
    """Asteroide irregular con forma de polígono aleatorio pero reproducible."""
    cx, cy = tamaño // 2, tamaño // 2
    r = tamaño // 2 - 2
    puntos = []
    lados = 8
    random.seed(tamaño * 7 + color[0])  # forma consistente por instancia
    for i in range(lados):
        angulo = (2 * math.pi / lados) * i
        radio = r * random.uniform(0.65, 1.0)
        x = cx + math.cos(angulo) * radio
        y = cy + math.sin(angulo) * radio
        puntos.append((x, y))
    random.seed()  # restaurar aleatoriedad
    pygame.draw.polygon(superficie, color, puntos)
    pygame.draw.polygon(superficie, (255, 200, 100), puntos, 1)
    # Detalle interior
    for i in range(2):
        px = cx + random.randint(-r // 3, r // 3)
        py = cy + random.randint(-r // 3, r // 3)
        pygame.draw.circle(superficie, (80, 60, 40), (px, py), random.randint(2, 4))


class EnemigoErratico(pygame.sprite.Sprite):
    TAMAÑO = 34

    def __init__(self, jugador, velocidad=2):
        super().__init__()
        # Color varía ligeramente por instancia
        tono = random.randint(120, 180)
        self._color = (tono, tono - 40, 20)
        self._velocidad_rot = random.choice([-1.5, -1, 1, 1.5])
        self._angulo = random.uniform(0, 360)

        self._base = pygame.Surface((self.TAMAÑO, self.TAMAÑO), pygame.SRCALPHA)
        _dibujar_asteroide(self._base, self.TAMAÑO, self._color)

        self.image = self._base.copy()
        self.rect = self.spawn_alejado(jugador)
        self.velocidad_x = random.choice([-velocidad, velocidad])
        self.velocidad_y = random.choice([-velocidad, velocidad])

    def spawn_alejado(self, jugador):
        while True:
            x, y = random.randint(50, ANCHO - 50), random.randint(50, ALTO - 50)
            if math.dist((x, y), jugador.rect.center) > 150:
                return self.image.get_rect(center=(x, y))

    def update(self, enemigos):
        self.rect.x += self.velocidad_x
        self.rect.y += self.velocidad_y

        if self.rect.left <= 0 or self.rect.right >= ANCHO:
            self.velocidad_x *= -1
        if self.rect.top <= 0 or self.rect.bottom >= ALTO:
            self.velocidad_y *= -1

        for e in enemigos:
            if e != self and self.rect.colliderect(e.rect):
                self.velocidad_x *= -1
                self.velocidad_y *= -1
                e.velocidad_x *= -1
                e.velocidad_y *= -1

        # Rotar asteroide
        self._angulo += self._velocidad_rot
        centro = self.rect.center
        self.image = pygame.transform.rotate(self._base, self._angulo)
        self.rect = self.image.get_rect(center=centro)
        self.rect.inflate_ip(-20, -20)