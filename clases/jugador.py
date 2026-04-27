import pygame
import math
from config import *


def _dibujar_nave(superficie, color_cuerpo, color_motor, color_cabina, tamaño):
    """
    Dibuja una nave espacial mirando hacia ARRIBA (ángulo 0).
    Se rota después según la dirección de movimiento.
    """
    s = tamaño
    cx, cy = s // 2, s // 2

    # Cuerpo principal (triángulo alargado)
    cuerpo = [
        (cx,          cy - s // 2 + 2),   # punta delantera
        (cx - s // 4, cy + s // 4),        # ala izquierda
        (cx,          cy + s // 6),        # centro trasero
        (cx + s // 4, cy + s // 4),        # ala derecha
    ]
    pygame.draw.polygon(superficie, color_cuerpo, cuerpo)

    # Motor / tobera
    motor = [
        (cx - s // 5, cy + s // 6),
        (cx + s // 5, cy + s // 6),
        (cx + s // 6, cy + s // 2 - 2),
        (cx - s // 6, cy + s // 2 - 2),
    ]
    pygame.draw.polygon(superficie, color_motor, motor)

    # Cabina (círculo pequeño)
    pygame.draw.circle(superficie, color_cabina, (cx, cy - s // 8), s // 7)

    # Contorno suave
    pygame.draw.polygon(superficie, BLANCO, cuerpo, 1)


class Jugador(pygame.sprite.Sprite):
    TAMAÑO = 44

    def __init__(self):
        super().__init__()
        self.velocidad = 5
        self.tiene_paquete = False
        self.paquete_tipo = ""

        # Dirección actual en grados (0 = arriba)
        self._angulo = 0.0
        self._angulo_objetivo = 0.0

        # Surface base (nave mirando arriba)
        self._base = pygame.Surface((self.TAMAÑO, self.TAMAÑO), pygame.SRCALPHA)
        _dibujar_nave(self._base, (0, 180, 255), (0, 80, 180), (180, 240, 255), self.TAMAÑO)

        self.image = self._base.copy()
        self.rect = self.image.get_rect(center=(ANCHO // 2, ALTO // 2))

        # Llama de propulsión
        self._frame_motor = 0
        self._moviendo = False

    # ------------------------------------------------------------------ #
    def update(self, teclas):
        dx, dy = 0, 0

        if teclas[pygame.K_w] and self.rect.top > 0:
            self.rect.y -= self.velocidad
            dy = -1
        if teclas[pygame.K_s] and self.rect.bottom < ALTO:
            self.rect.y += self.velocidad
            dy = 1
        if teclas[pygame.K_a] and self.rect.left > 0:
            self.rect.x -= self.velocidad
            dx = -1
        if teclas[pygame.K_d] and self.rect.right < ANCHO:
            self.rect.x += self.velocidad
            dx = 1

        self._moviendo = (dx != 0 or dy != 0)

        # Calcular ángulo objetivo según dirección
        if dx != 0 or dy != 0:
            # atan2 da el ángulo en radianes; pygame rota en sentido horario
            angulo_rad = math.atan2(dx, -dy)   # 0 = arriba
            self._angulo_objetivo = math.degrees(angulo_rad)

        # Interpolación suave del ángulo (lerp circular)
        diff = (self._angulo_objetivo - self._angulo + 180) % 360 - 180
        self._angulo += diff * 0.18

        # Rotar imagen base
        centro = self.rect.center
        self.image = pygame.transform.rotate(self._base, -self._angulo)
        self.rect = self.image.get_rect(center=centro)
        self.rect.inflate_ip(-20, -20)

        # Animar motor
        self._frame_motor = (self._frame_motor + 1) % 6
