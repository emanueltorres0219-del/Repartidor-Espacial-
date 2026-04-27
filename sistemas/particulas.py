import pygame
import random
import math

class Particula:
    def __init__(self, x, y, color, velocidad, angulo, vida, tamaño, gravedad=0):
        self.x = float(x)
        self.y = float(y)
        self.color = color
        self.vx = math.cos(angulo) * velocidad
        self.vy = math.sin(angulo) * velocidad
        self.vida = vida
        self.vida_max = vida
        self.tamaño = tamaño
        self.tamaño_inicial = tamaño
        self.gravedad = gravedad

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += self.gravedad
        self.vx *= 0.97  # fricción suave
        self.vida -= 1
        # Tamaño se reduce con la vida
        self.tamaño = self.tamaño_inicial * (self.vida / self.vida_max)

    def draw(self, surface):
        if self.vida <= 0:
            return
        # Alpha simulado mezclando con negro
        alpha = int(255 * (self.vida / self.vida_max))
        r = int(self.color[0] * (self.vida / self.vida_max))
        g = int(self.color[1] * (self.vida / self.vida_max))
        b = int(self.color[2] * (self.vida / self.vida_max))
        color_fade = (
            max(0, min(255, r)),
            max(0, min(255, g)),
            max(0, min(255, b))
        )
        if self.tamaño >= 1:
            pygame.draw.circle(surface, color_fade, (int(self.x), int(self.y)), int(self.tamaño))

    @property
    def muerta(self):
        return self.vida <= 0


class SistemaParticulas:
    def __init__(self):
        self.particulas = []

    def explosion_muerte(self, x, y):
        """💥 Explosión grande cuando el jugador muere"""
        colores = [
            (255, 80, 0),    # naranja
            (255, 200, 0),   # amarillo
            (255, 50, 50),   # rojo
            (255, 255, 255), # blanco
        ]
        # Onda expansiva exterior
        for _ in range(60):
            angulo = random.uniform(0, math.pi * 2)
            velocidad = random.uniform(3, 9)
            vida = random.randint(25, 50)
            tamaño = random.uniform(3, 7)
            color = random.choice(colores)
            self.particulas.append(
                Particula(x, y, color, velocidad, angulo, vida, tamaño, gravedad=0.15)
            )
        # Chispas rápidas
        for _ in range(30):
            angulo = random.uniform(0, math.pi * 2)
            velocidad = random.uniform(6, 14)
            vida = random.randint(10, 25)
            tamaño = random.uniform(1, 3)
            self.particulas.append(
                Particula(x, y, (255, 255, 200), velocidad, angulo, vida, tamaño, gravedad=0.3)
            )

    def destello_entrega(self, x, y):
        """✨ Destello verde al entregar un paquete exitosamente"""
        colores = [
            (0, 255, 100),   # verde brillante
            (100, 255, 200), # verde agua
            (200, 255, 100), # verde lima
            (255, 255, 255), # blanco
        ]
        # Partículas hacia arriba (efecto de éxito)
        for _ in range(35):
            angulo = random.uniform(-math.pi, 0)  # solo hacia arriba
            velocidad = random.uniform(2, 7)
            vida = random.randint(20, 40)
            tamaño = random.uniform(2, 5)
            color = random.choice(colores)
            self.particulas.append(
                Particula(x, y, color, velocidad, angulo, vida, tamaño, gravedad=-0.05)
            )
        # Anillo expansivo
        for i in range(20):
            angulo = (2 * math.pi / 20) * i
            velocidad = random.uniform(4, 6)
            vida = random.randint(15, 25)
            tamaño = random.uniform(3, 6)
            self.particulas.append(
                Particula(x, y, (0, 255, 150), velocidad, angulo, vida, tamaño)
            )

    def chispazo_recoleccion(self, x, y):
        """⚡ Chispazo al recoger un paquete"""
        colores = [
            (150, 50, 255),  # morado
            (200, 100, 255), # lila
            (255, 255, 100), # amarillo
            (255, 200, 255), # rosa
        ]
        for _ in range(20):
            angulo = random.uniform(0, math.pi * 2)
            velocidad = random.uniform(2, 6)
            vida = random.randint(10, 22)
            tamaño = random.uniform(2, 4)
            color = random.choice(colores)
            self.particulas.append(
                Particula(x, y, color, velocidad, angulo, vida, tamaño, gravedad=0.1)
            )

    def update(self):
        """Actualiza todas las partículas y elimina las muertas"""
        self.particulas = [p for p in self.particulas if not p.muerta]
        for p in self.particulas:
            p.update()

    def draw(self, surface):
        """Dibuja todas las partículas"""
        for p in self.particulas:
            p.draw(surface)
