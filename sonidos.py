import pygame, os
from config import CONFIG

sonidos = {}

def cargar_sonidos():
    base = os.path.dirname(__file__)

    def cargar(nombre, carpeta, archivo):
        ruta = os.path.join(base, "sonidos", carpeta, archivo)
        if os.path.exists(ruta):
            sonidos[nombre] = pygame.mixer.Sound(ruta)
            sonidos[nombre].set_volume(CONFIG["volumen_fx"])
        else:
            print(f"[WARN] No se encontró: {ruta}")

    # 🔊 EFECTOS
    cargar("boton", "efectos", "boton.wav")
    cargar("recoger", "efectos", "paquete.wav")
    cargar("entregar", "efectos", "cliente.wav")
    cargar("poder", "efectos", "invencibilidad.wav")
    cargar("gameover", "efectos", "Game Over.wav")


def reproducir(nombre):
    if nombre in sonidos:
        sonidos[nombre].play()


def actualizar_volumen():
    for s in sonidos.values():
        s.set_volume(CONFIG["volumen_fx"])


def set_musica(nombre):
    base = os.path.dirname(__file__)

    rutas = {
        "menu": os.path.join(base, "sonidos", "fondo", "Menu.wav"),
        "facil": os.path.join(base, "sonidos", "fondo", "diffacil.wav"),
        "medio": os.path.join(base, "sonidos", "fondo", "difnormal.wav"),
        "dificil": os.path.join(base, "sonidos", "fondo", "difdificil.wav"),
    }

    ruta = rutas.get(nombre)

    if ruta and os.path.exists(ruta):
        pygame.mixer.music.load(ruta)
        pygame.mixer.music.play(-1)
        pygame.mixer.music.set_volume(CONFIG["volumen_music"])
    else:
        print(f"[WARN] Música no encontrada: {ruta}")