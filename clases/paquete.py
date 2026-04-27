import pygame, random, math
from config import *


def _dibujar_capsula(superficie, tamaño, color):
    """Cápsula espacial con detalles."""
    s = tamaño
    cx, cy = s // 2, s // 2

    pygame.draw.ellipse(superficie, color,
                        (cx - s // 3, cy - s // 2 + 2, s * 2 // 3, s - 4))

    pygame.draw.rect(superficie, (255, 255, 255),
                     (cx - s // 3 + 1, cy - 2, s * 2 // 3 - 2, 4))

    pygame.draw.circle(superficie, (180, 230, 255), (cx, cy - s // 6), s // 6)
    pygame.draw.circle(superficie, (220, 245, 255), (cx - 1, cy - s // 6 - 1), s // 10)

    pygame.draw.ellipse(superficie, BLANCO,
                        (cx - s // 3, cy - s // 2 + 2, s * 2 // 3, s - 4), 1)


class Paquete(pygame.sprite.Sprite):
    TAMAÑO = 26

    def __init__(self):
        super().__init__()
        self.tipo = random.choice(TIPOS_PAQUETE)

        colores = {
            TIPOS_PAQUETE[0]: (180, 80, 200),
            TIPOS_PAQUETE[1]: (80, 200, 80),
            TIPOS_PAQUETE[2]: (80, 140, 255),
            TIPOS_PAQUETE[3]: (255, 200, 40),
            TIPOS_PAQUETE[4]: (255, 100, 60),
        }
        self._color = colores.get(self.tipo, MORADO)

        self._base = pygame.Surface((self.TAMAÑO, self.TAMAÑO), pygame.SRCALPHA)
        _dibujar_capsula(self._base, self.TAMAÑO, self._color)

        self.image = self._base.copy()
        self.rect = self.image.get_rect(
            center=(random.randint(50, ANCHO - 50), random.randint(50, ALTO - 50))
        )

        # 🔧 HITBOX MÁS PEQUEÑA (SOLO UNA VEZ)
        self.rect = self.rect.inflate(-12, -12)

        # Flotación
        self._tick = random.uniform(0, math.pi * 2)
        self._origen_y = float(self.rect.y)

    def update(self):
        """Flotación suave + rotación lenta."""
        self._tick += 0.05
        self.rect.y = int(self._origen_y + math.sin(self._tick) * 4)