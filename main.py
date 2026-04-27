import os
os.environ.setdefault("NUMPY_DISABLE_CPU_DISPATCHER", "1")

import pygame, random, sys
from config import *
from basedatos import crear_bd, insertar_puntaje

# ── Entidades ─────────────────────────────────────────
from clases.jugador import Jugador
from clases.enemigo_erratico import EnemigoErratico
from clases.enemigo_perseguidor import EnemigoPerseguidor
from clases.paquete import Paquete
from clases.cliente import Cliente
from clases.obstaculo import Obstaculo
from clases.poder import generar_poder

# ── UI ────────────────────────────────────────────────
from ui.funciones import (
    mostrar_texto, pantalla_inicio, pantalla_game_over,
    pantalla_nombre, pantalla_puntajes, pantalla_pausa,
    pantalla_configuracion
)

# ── Sistemas ─────────────────────────────────────────
from sistemas.particulas import SistemaParticulas
from sistemas.fondo_arcade import FondoArcade

# ── SONIDO ────────────────────────────────────────────
from sonidos import cargar_sonidos, reproducir, set_musica

pygame.init()
ventana = pygame.display.set_mode((ANCHO, ALTO)) 
reloj = pygame.time.Clock()
class EstadoControles:
    def __init__(self, teclas):
        self.teclas = teclas

    def __getitem__(self, key):
        controles = CONFIG["controles"]

        if key == "arriba":
            return bool(self.teclas[controles["arriba"]]) or bool(self.teclas[pygame.K_UP])
        elif key == "abajo":
            return bool(self.teclas[controles["abajo"]]) or bool(self.teclas[pygame.K_DOWN])
        elif key == "izquierda":
            return bool(self.teclas[controles["izquierda"]]) or bool(self.teclas[pygame.K_LEFT])
        elif key == "derecha":
            return bool(self.teclas[controles["derecha"]]) or bool(self.teclas[pygame.K_RIGHT])

        return bool(self.teclas[key])


def obtener_config_dificultad(dificultad):
    if dificultad == "facil":
        set_musica("facil")
        return {
            "dificultad_id": 1,
            "vel_erratico": 1,
            "vel_perseguidor": 1.5,
            "cantidad_erraticos": 2,
            "cantidad_obs": 3,
            "spawn_rate": 5,
        }

    elif dificultad == "medio":
        set_musica("medio")
        return {
            "dificultad_id": 2,
            "vel_erratico": 2,
            "vel_perseguidor": 2,
            "cantidad_erraticos": 3,
            "cantidad_obs": 5,
            "spawn_rate": 3,
        }

    else:
        set_musica("dificil")
        return {
            "dificultad_id": 3,
            "vel_erratico": 3,
            "vel_perseguidor": 2.5,
            "cantidad_erraticos": 4,
            "cantidad_obs": 7,
            "spawn_rate": 2,
        }


def ejecutar_partida(nombre, dificultad):
    cfg = obtener_config_dificultad(dificultad)
    
    jugador = Jugador()
    enemigos_erraticos = pygame.sprite.Group()
    enemigo_perseguidor = EnemigoPerseguidor(jugador, velocidad=cfg["vel_perseguidor"])
    paquetes = pygame.sprite.Group()
    clientes = pygame.sprite.Group()
    obstaculos = pygame.sprite.Group()
    poderes = pygame.sprite.Group()
    todos = pygame.sprite.Group()

    todos.add(jugador, enemigo_perseguidor)

    paquete_inicial = Paquete()
    paquetes.add(paquete_inicial)
    todos.add(paquete_inicial)

    for _ in range(cfg["cantidad_erraticos"]):
        e = EnemigoErratico(jugador, velocidad=cfg["vel_erratico"])
        enemigos_erraticos.add(e)
        todos.add(e)

    def regenerar_obstaculos():
        for o in obstaculos:
            todos.remove(o)
        obstaculos.empty()

        for _ in range(cfg["cantidad_obs"]):
            o = Obstaculo(jugador)
            obstaculos.add(o)
            todos.add(o)

    regenerar_obstaculos()

    puntaje = 0
    corriendo = True

    poder_activo = None
    tiempo_poder = 0
    cooldown_poder = 0

    particulas = SistemaParticulas()
    fondo = FondoArcade(ANCHO, ALTO)

    while corriendo:
        reloj.tick(FPS)
        teclas = EstadoControles(pygame.key.get_pressed())

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "salir"

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    snapshot = ventana.copy()
                    resultado = pantalla_pausa(snapshot)

                    if resultado == "reiniciar":
                        return "reiniciar"

        # ── UPDATE ─────────────────────────────────────
        jugador.update(teclas)

        for e in enemigos_erraticos:
            e.update(enemigos_erraticos)

        if poder_activo != "invisible":
            enemigo_perseguidor.update()

        paquetes.update()
        clientes.update()
        obstaculos.update()
        poderes.update()

        # ===== SPAWN PODER =====
        if poder_activo is None:
            if cooldown_poder <= 0 and len(poderes) == 0:
                if cooldown_poder <= 0:
                    p = generar_poder(jugador)
                    poderes.add(p)
                    todos.add(p)
                    cooldown_poder = 5 * FPS
            else:
                cooldown_poder -= 1

        # ===== RECOGER PODER =====
        colision_poder = pygame.sprite.spritecollide(jugador, poderes, True)

        if colision_poder:
            poder = colision_poder[0]
            reproducir("poder")

            if poder.tipo == "iman":
                if not jugador.tiene_paquete:
                    jugador.tiene_paquete = True
                    jugador.paquete_tipo = random.choice(TIPOS_PAQUETE)

                    cliente = Cliente()
                    clientes.add(cliente)
                    todos.add(cliente)

                    particulas.chispazo_recoleccion(*jugador.rect.center)

                cooldown_poder = 10 * FPS
                poder_activo = None

            else:
                poder_activo = poder.tipo
                tiempo_poder = 5 * FPS

        # ===== DURACIÓN =====
        if poder_activo:
            tiempo_poder -= 1
            if tiempo_poder <= 0:
                poder_activo = None

        # ===== EFECTOS =====
        jugador.velocidad = 6 if poder_activo == "turbo" else 4

        # ===== PAQUETES =====
        if pygame.sprite.spritecollide(jugador, paquetes, True):
            if not jugador.tiene_paquete:
                jugador.tiene_paquete = True
                jugador.paquete_tipo = random.choice(TIPOS_PAQUETE)

                cliente = Cliente()
                clientes.add(cliente)
                todos.add(cliente)

                reproducir("recoger")
                particulas.chispazo_recoleccion(*jugador.rect.center)

        if jugador.tiene_paquete and pygame.sprite.spritecollide(jugador, clientes, True):
            puntaje += 1
            jugador.tiene_paquete = False
            jugador.paquete_tipo = ""

            nuevo_paquete = Paquete()
            paquetes.add(nuevo_paquete)
            todos.add(nuevo_paquete)

            reproducir("entregar")
            particulas.destello_entrega(*jugador.rect.center)

            if puntaje % cfg["spawn_rate"] == 0:
                e = EnemigoErratico(jugador, velocidad=cfg["vel_erratico"])
                enemigos_erraticos.add(e)
                todos.add(e)

            regenerar_obstaculos()

        # ===== COLISIONES =====
        colision_erraticos = pygame.sprite.spritecollide(jugador, enemigos_erraticos, False)
        colision_obstaculos = pygame.sprite.spritecollide(jugador, obstaculos, False)
        colision_perseguidor = pygame.sprite.collide_rect(jugador, enemigo_perseguidor)

        if poder_activo == "escudo":
            colision_final = False
        elif poder_activo == "invisible":
            colision_final = colision_erraticos or colision_obstaculos
        else:
            colision_final = colision_erraticos or colision_obstaculos or colision_perseguidor

        if colision_final:
            reproducir("gameover")
            particulas.explosion_muerte(*jugador.rect.center)

            for _ in range(30):
                fondo.update()
                fondo.draw(ventana)
                todos.draw(ventana)
                particulas.update()
                particulas.draw(ventana)
                pygame.display.flip()
                reloj.tick(FPS)

            insertar_puntaje(nombre, puntaje, cfg["dificultad_id"])

            resultado = pantalla_game_over(puntaje)

            if resultado == "reiniciar":
                return "reiniciar"
            elif resultado == "menu":
                return "menu"
            else:
                return "salir"

        # ── DIBUJO ─────────────────────────────────────
        fondo.update()
        fondo.draw(ventana)
        todos.draw(ventana)

        particulas.update()
        particulas.draw(ventana)

        mostrar_texto(f"Puntaje: {puntaje}", 25, BLANCO, 70, 20)

        if jugador.tiene_paquete:
            mostrar_texto(f"Cargando: {jugador.paquete_tipo}", 20,
                          (180, 255, 180), ANCHO // 2, 20)

        if poder_activo:
            segundos = tiempo_poder // FPS
            mostrar_texto(f"Poder: {poder_activo} ({segundos}s)", 20,
                          (255, 255, 100), ANCHO // 2, 50)

        pygame.display.flip()

    return "menu"


def main():
    pygame.mixer.init()
    cargar_sonidos()
    crear_bd()

    while True:
        set_musica("menu")

        opcion = pantalla_inicio()

        if opcion == "puntajes":
            pantalla_puntajes()
            continue

        elif opcion == "config":
            pantalla_configuracion()
            continue

        elif opcion == "salir":
            return "salir"

        dificultad = opcion
        nombre = pantalla_nombre()

        while True:
            resultado = ejecutar_partida(nombre, dificultad)

            if resultado == "reiniciar":
                continue

            elif resultado == "menu":
                break

            else:
                return "salir"


if __name__ == "__main__":
    main()