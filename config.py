import pygame

# =====================
# CONFIGURACIÓN INICIAL
# =====================
ANCHO, ALTO = 800, 600
FPS = 60

import pygame

ANCHO = 1000
ALTO = 600

pygame.init()
ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Repartidor Espacial")


def inicializar_juego():
    global ventana, reloj
    pygame.init()
    ventana = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Repartidor Express - Entregas Reales")
    reloj = pygame.time.Clock()

# =====================
# COLORES
# =====================
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
ROJO = (200, 0, 0)
AZUL = (0, 100, 255)
VERDE = (0, 200, 0)
MORADO = (150, 0, 150)
MARRON = (139, 69, 19)
GRIS = (0,255,250)

TIPOS_PAQUETE = [
    "Paquete de Bateria",
    "Paquete de Ropa",
    "Paquete de Documentos",
    "Paquete de Comida",
    "Paquete de Juguetes"
]
# =====================
# CONFIGURACIÓN DINÁMICA
# =====================

CONFIG = {
    "volumen_fx": 0.5,
    "volumen_music": 0.5,
    "controles": {
        "arriba": pygame.K_w,
        "abajo": pygame.K_s,
        "izquierda": pygame.K_a,
        "derecha": pygame.K_d
    }
}