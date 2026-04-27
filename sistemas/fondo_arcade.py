import pygame
import math


class FondoArcade:
    """
    Fondo animado estilo arcade retro.
    - Grid de perspectiva neón (estilo synthwave)
    - Estrellas/partículas de fondo flotantes
    - Pulso de color suave

    Uso:
        fondo = FondoArcade(ANCHO, ALTO)
        # en el loop:
        fondo.update()
        fondo.draw(ventana)
    """

    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
        self.tick = 0

        # ── Estrellas de fondo ──────────────────────────────────────────
        self.estrellas = [
            {
                "x": __import__("random").randint(0, ancho),
                "y": __import__("random").randint(0, alto),
                "radio": __import__("random").uniform(0.5, 2.5),
                "brillo": __import__("random").randint(80, 200),
                "fase": __import__("random").uniform(0, math.pi * 2),
            }
            for _ in range(60)
        ]

        # ── Surface del grid (se regenera cada frame con alpha) ─────────
        self._grid_surface = pygame.Surface((ancho, alto), pygame.SRCALPHA)

        # ── Colores base ────────────────────────────────────────────────
        self.COLOR_FONDO   = (8, 5, 20)        # casi negro violeta
        self.COLOR_GRID_H  = (0, 255, 180)     # cyan-verde neón
        self.COLOR_GRID_V  = (180, 0, 255)     # morado neón
        self.COLOR_ESTRELLA = (200, 220, 255)  # blanco azulado

    # ------------------------------------------------------------------ #
    def update(self):
        self.tick += 1

    # ------------------------------------------------------------------ #
    def draw(self, surface):
        # 1. Fondo sólido oscuro
        surface.fill(self.COLOR_FONDO)

        # 2. Estrellas parpadeantes
        for s in self.estrellas:
            brillo = int(s["brillo"] * (0.6 + 0.4 * math.sin(self.tick * 0.03 + s["fase"])))
            color = (brillo, brillo, min(255, brillo + 40))
            pygame.draw.circle(surface, color, (int(s["x"]), int(s["y"])), int(s["radio"]))

        # 3. Grid de perspectiva animado
        self._dibujar_grid(surface)

        # 4. Viñeta oscura en los bordes (da profundidad)
        self._dibujar_vignette(surface)

    # ------------------------------------------------------------------ #
    def _dibujar_grid(self, surface):
        """Grid estilo synthwave con scroll vertical y pulso de color."""
        self._grid_surface.fill((0, 0, 0, 0))  # limpiar con transparencia

        scroll = (self.tick * 1.5) % 40        # velocidad de scroll
        pulso  = 0.4 + 0.3 * math.sin(self.tick * 0.04)  # brillo pulsante

        horizonte_y = int(self.alto * 0.52)    # línea del horizonte

        # ── Líneas horizontales (perspectiva) ──
        lineas_h = 14
        for i in range(lineas_h + 1):
            t = (i / lineas_h + scroll / (self.alto * 0.5)) % 1.0
            # Perspectiva: las líneas se acercan más hacia abajo
            t_persp = t ** 1.6
            y = int(horizonte_y + t_persp * (self.alto - horizonte_y))
            if y > self.alto:
                continue
            grosor = max(1, int(t_persp * 2))
            alpha = int(180 * pulso * t_persp)
            alpha = min(200, alpha)
            r, g, b = self.COLOR_GRID_H
            pygame.draw.line(
                self._grid_surface,
                (r, g, b, alpha),
                (0, y), (self.ancho, y),
                grosor
            )

        # ── Líneas verticales (perspectiva desde centro) ──
        lineas_v = 12
        cx = self.ancho // 2
        for i in range(-lineas_v // 2, lineas_v // 2 + 1):
            t_v = abs(i) / (lineas_v // 2) if i != 0 else 0
            # En el horizonte convergen al centro, abajo se separan
            x_top = cx + i * 18
            x_bot = cx + i * (self.ancho // lineas_v)
            alpha = int(160 * pulso * (0.3 + 0.7 * t_v))
            alpha = min(180, alpha)
            r, g, b = self.COLOR_GRID_V
            pygame.draw.line(
                self._grid_surface,
                (r, g, b, alpha),
                (x_top, horizonte_y),
                (x_bot, self.alto),
                1
            )

        # ── Línea del horizonte brillante ──
        brillo_h = int(220 * pulso)
        pygame.draw.line(
            self._grid_surface,
            (0, brillo_h, int(brillo_h * 0.7), brillo_h),
            (0, horizonte_y), (self.ancho, horizonte_y),
            2
        )

        surface.blit(self._grid_surface, (0, 0))

    # ------------------------------------------------------------------ #
    def _dibujar_vignette(self, surface):
        """Viñeta oscura en bordes para dar profundidad."""
        v = pygame.Surface((self.ancho, self.alto), pygame.SRCALPHA)
        pasos = 60
        for i in range(pasos):
            alpha = int(120 * (i / pasos) ** 2)
            rect = pygame.Rect(i, i, self.ancho - i * 2, self.alto - i * 2)
            pygame.draw.rect(v, (0, 0, 0, 0), rect)  # interior transparente
        # Bordes oscuros
        for i in range(pasos):
            alpha = int(110 * ((pasos - i) / pasos) ** 2)
            pygame.draw.rect(v, (0, 0, 0, alpha),
                             pygame.Rect(i, i, self.ancho - i * 2, self.alto - i * 2), 1)
        surface.blit(v, (0, 0))
