import pygame, random, math
from config import *


def _dibujar_nave_enemiga(superficie, tamaño):
    """Nave enemiga agresiva mirando hacia ARRIBA."""
    s = tamaño
    cx, cy = s // 2, s // 2

    # Cuerpo — forma de diamante alargado
    cuerpo = [
        (cx,              cy - s // 2 + 2),  # punta
        (cx - s // 3,     cy),               # ala izq
        (cx - s // 5,     cy + s // 3),      # cola izq
        (cx + s // 5,     cy + s // 3),      # cola der
        (cx + s // 3,     cy),               # ala der
    ]
    pygame.draw.polygon(superficie, (200, 30, 30), cuerpo)

    # Detalles — líneas de energía
    pygame.draw.line(superficie, (255, 80, 80),
                     (cx, cy - s // 2 + 4), (cx, cy + s // 4), 2)

    # Cañón central
    pygame.draw.rect(superficie, (255, 120, 0),
                     (cx - 2, cy - s // 2 + 2, 4, s // 4))

    # Ojos / sensores
    pygame.draw.circle(superficie, (255, 200, 0), (cx - s // 6, cy - 2), 3)
    pygame.draw.circle(superficie, (255, 200, 0), (cx + s // 6, cy - 2), 3)

    # Contorno
    pygame.draw.polygon(superficie, (255, 60, 60), cuerpo, 1)


class EnemigoPerseguidor(pygame.sprite.Sprite):
    TAMAÑO = 38

    def __init__(self, jugador, velocidad=2):
        super().__init__()
        self.jugador = jugador
        self.velocidad = velocidad
        self._angulo = 0.0

        self._base = pygame.Surface((self.TAMAÑO, self.TAMAÑO), pygame.SRCALPHA)
        _dibujar_nave_enemiga(self._base, self.TAMAÑO)

        self.image = self._base.copy()
        self.rect = self.spawn_alejado(jugador)

    def spawn_alejado(self, jugador):
        while True:
            x, y = random.randint(50, ANCHO - 50), random.randint(50, ALTO - 50)
            if math.dist((x, y), jugador.rect.center) > 200:
                return self.image.get_rect(center=(x, y))

    def update(self):
        dx = self.jugador.rect.x - self.rect.x
        dy = self.jugador.rect.y - self.rect.y

        if dx != 0:
            self.rect.x += self.velocidad * (dx // abs(dx))
        if dy != 0:
            self.rect.y += self.velocidad * (dy // abs(dy))

        # Rotar hacia el jugador
        if dx != 0 or dy != 0:
            angulo_obj = math.degrees(math.atan2(dx, -dy))
            diff = (angulo_obj - self._angulo + 180) % 360 - 180
            self._angulo += diff * 0.12

        centro = self.rect.center
        self.image = pygame.transform.rotate(self._base, -self._angulo)
        self.rect = self.image.get_rect(center=centro)
        self.rect.inflate_ip(-20, -20)