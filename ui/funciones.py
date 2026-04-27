import pygame, sys, math, random
from config import *
from basedatos import obtener_mejores_puntajes
from sonidos import reproducir, actualizar_volumen
from config import CONFIG

# ══════════════════════════════════════════════════════════════════════
#  UTILIDADES COMPARTIDAS
# ══════════════════════════════════════════════════════════════════════

def mostrar_texto(texto, tamaño, color, x, y):
    fuente = pygame.font.SysFont("Arial", tamaño)
    superficie = fuente.render(texto, True, color)
    rect = superficie.get_rect(center=(x, y))
    ventana.blit(superficie, rect)


def _fuente(tamaño):
    return pygame.font.SysFont("Arial", tamaño, bold=True)


def _nombre_tecla(tecla):
    return pygame.key.name(tecla).upper()


def _dibujar_barra(x, y, w, h, valor, color_lleno, color_vacio=(40, 40, 50)):
    pygame.draw.rect(ventana, color_vacio, (x, y, w, h), border_radius=6)
    if valor < 0:
        valor = 0
    if valor > 1:
        valor = 1
    pygame.draw.rect(ventana, color_lleno, (x, y, int(w * valor), h), border_radius=6)
    pygame.draw.rect(ventana, (180, 180, 180), (x, y, w, h), 2, border_radius=6)


class _FondoMenu:
    def __init__(self):
        self.tick = 0
        self.estrellas = [
            {
                "x": random.randint(0, ANCHO),
                "y": random.randint(0, ALTO),
                "radio": random.uniform(0.5, 2.2),
                "brillo": random.randint(80, 210),
                "fase": random.uniform(0, math.pi * 2),
                "vel": random.uniform(0.2, 0.6),
            }
            for _ in range(80)
        ]
        self._surf = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)

    def update(self):
        self.tick += 1
        for s in self.estrellas:
            s["y"] += s["vel"]
            if s["y"] > ALTO:
                s["y"] = 0
                s["x"] = random.randint(0, ANCHO)

    def draw(self, surface):
        surface.fill((5, 3, 18))
        for s in self.estrellas:
            b = int(s["brillo"] * (0.6 + 0.4 * math.sin(self.tick * 0.04 + s["fase"])))
            pygame.draw.circle(surface, (b, b, min(255, b + 50)),
                               (int(s["x"]), int(s["y"])), int(s["radio"]))
        self._surf.fill((0, 0, 0, 0))
        pulso = 0.35 + 0.2 * math.sin(self.tick * 0.03)
        horizonte = int(ALTO * 0.75)
        scroll = (self.tick * 1.2) % 40
        for i in range(10):
            t = ((i / 10) + scroll / ALTO) % 1.0
            t2 = t ** 1.8
            y = int(horizonte + t2 * (ALTO - horizonte))
            if y > ALTO:
                continue
            alpha = int(100 * pulso * t2)
            pygame.draw.line(self._surf, (0, 200, 160, min(120, alpha)),
                             (0, y), (ANCHO, y), 1)
        cx = ANCHO // 2
        for i in range(-6, 7):
            x_top = cx + i * 22
            x_bot = cx + i * (ANCHO // 10)
            alpha = int(80 * pulso)
            pygame.draw.line(self._surf, (140, 0, 220, alpha),
                             (x_top, horizonte), (x_bot, ALTO), 1)
        surface.blit(self._surf, (0, 0))


def _panel_neon(x, y, w, h, color=(0, 180, 140), alpha=60):
    s = pygame.Surface((w, h), pygame.SRCALPHA)
    s.fill((*color, alpha))
    pygame.draw.rect(s, (*color, 200), (0, 0, w, h), 2, border_radius=8)
    ventana.blit(s, (x, y))


def _titulo(texto, y, tick):
    pulso = int(200 + 55 * math.sin(tick * 0.05))
    sombra = _fuente(52)
    principal = _fuente(50)
    s1 = sombra.render(texto, True, (0, pulso // 2, pulso // 3))
    ventana.blit(s1, s1.get_rect(center=(ANCHO // 2 + 2, y + 2)))
    s2 = principal.render(texto, True, (100, 255, 210))
    ventana.blit(s2, s2.get_rect(center=(ANCHO // 2, y)))


def _linea_neon(y, color=(0, 200, 160)):
    s = pygame.Surface((ANCHO - 100, 2), pygame.SRCALPHA)
    s.fill((*color, 180))
    ventana.blit(s, (50, y))


# ══════════════════════════════════════════════════════════════════════
#  PANTALLA DE INICIO
# ══════════════════════════════════════════════════════════════════════

def pantalla_inicio():
    fondo = _FondoMenu()
    tick = 0
    opciones = ["Jugar", "Tutorial", "Puntajes", "Configuracion", "Salir"]
    seleccion = 0

    while True:
        fondo.update()
        fondo.draw(ventana)
        tick += 1

        # 1. Título y línea superior
        _titulo("Repartidor Espacial", ALTO // 2 - 160, tick)
        _linea_neon(ALTO // 2 - 125)

        # 2. PANEL CENTRAL: Lo hacemos más ancho (380) y más alto (320)
        # para que el selector de 340 quepa adentro y "Salir" no se salga.
        panel_y = ALTO // 2 - 100
        _panel_neon(ANCHO // 2 - 190, panel_y, 380, 320, alpha=50)

        for i, opcion in enumerate(opciones):
            # Espaciado vertical (y) ajustado para 5 opciones
            y = panel_y + 45 + i * 55 
            
            if i == seleccion:
                # 3. SELECTOR: Mantenemos 340 de ancho para "Configuracion"
                sel_s = pygame.Surface((340, 44), pygame.SRCALPHA)
                sel_s.fill((0, 200, 150, 40))
                # Centrado matemático: Ancho total / 2 - Mitad del selector (170)
                ventana.blit(sel_s, (ANCHO // 2 - 170, y - 22))
                
                mostrar_texto(f">>  {opcion}", 34, (0, 255, 180), ANCHO // 2, y)
            else:
                mostrar_texto(opcion, 26, (120, 180, 160), ANCHO // 2, y)

        # 4. LÍNEA INFERIOR Y AYUDA: Bajamos todo para que no choque con el panel
        _linea_neon(ALTO // 2 + 230) 
        mostrar_texto("W/S o flechas para mover  |  ENTER para confirmar",
                      18, (80, 140, 120), ANCHO // 2, ALTO // 2 + 255)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_w, pygame.K_UP):
                    seleccion = (seleccion - 1) % len(opciones)
                    reproducir("boton")
                elif event.key in (pygame.K_s, pygame.K_DOWN):
                    seleccion = (seleccion + 1) % len(opciones)
                    reproducir("boton")
                elif event.key == pygame.K_RETURN:
                    reproducir("boton")
                    if seleccion == 0:
                        resultado = _pantalla_dificultad(fondo)
                        if resultado in ("facil", "medio", "dificil"):
                            return resultado
                    elif seleccion == 1:
                        pantalla_tutorial(fondo)
                    elif seleccion == 2:
                        pantalla_puntajes()
                    elif seleccion == 3:
                        pantalla_configuracion()
                    elif seleccion == 4:
                        pygame.quit()
                        sys.exit()
# ══════════════════════════════════════════════════════════════════════
#  PANTALLA DE DIFICULTAD
# ══════════════════════════════════════════════════════════════════════

def _pantalla_dificultad(fondo):
    tick = 0
    opciones = ["Facil", "Medio", "Dificil"]
    retornos = ["facil", "medio", "dificil"]
    colores = [(0, 220, 100), (220, 200, 0), (220, 60, 60)]
    descrip = [
        "Pocos enemigos  |  Spawn lento",
        "Velocidad media  |  Mas asteroides",
        "Maxima velocidad  |  Sin piedad",
    ]
    seleccion = 0

    while True:
        fondo.update()
        fondo.draw(ventana)
        tick += 1

        _titulo("Selecciona Dificultad", ALTO // 2 - 170, tick)
        _linea_neon(ALTO // 2 - 135)

        panel_y = ALTO // 2 - 120
        _panel_neon(ANCHO // 2 - 190, panel_y, 380, 255, alpha=50)

        for i, opcion in enumerate(opciones):
            y = panel_y + 50 + i * 72
            color = colores[i] if i == seleccion else (100, 120, 110)
            if i == seleccion:
                sel_s = pygame.Surface((360, 58), pygame.SRCALPHA)
                sel_s.fill((*colores[i], 30))
                ventana.blit(sel_s, (ANCHO // 2 - 180, y - 30))
                mostrar_texto(f">>  {opcion}", 36, color, ANCHO // 2, y - 10)
                mostrar_texto(descrip[i], 18, (160, 200, 180), ANCHO // 2, y + 20)
            else:
                mostrar_texto(opcion, 28, color, ANCHO // 2, y)

        _linea_neon(ALTO // 2 + 150)
        mostrar_texto("W/S o flechas para mover  |  ENTER para confirmar  |  ESC para volver",
                      17, (80, 140, 120), ANCHO // 2, ALTO // 2 + 172)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_w, pygame.K_UP):
                    seleccion = (seleccion - 1) % len(opciones)
                    reproducir("boton")

                elif event.key in (pygame.K_s, pygame.K_DOWN):
                    seleccion = (seleccion + 1) % len(opciones)
                    reproducir("boton")

                elif event.key == pygame.K_RETURN:
                    reproducir("boton")
                    return retornos[seleccion]

                elif event.key == pygame.K_ESCAPE:
                    reproducir("boton")
                    return "menu"


# ══════════════════════════════════════════════════════════════════════
#  PANTALLA DE NOMBRE
# ══════════════════════════════════════════════════════════════════════

def pantalla_nombre():
    fondo = _FondoMenu()
    nombre = ""
    tick = 0
    fuente_input = pygame.font.SysFont("Arial", 36, bold=True)

    while True:
        fondo.update()
        fondo.draw(ventana)
        tick += 1

        _titulo("Como te llamas, piloto?", ALTO // 2 - 150, tick)
        _linea_neon(ALTO // 2 - 115)

        box_w, box_h = 340, 52
        box_x = ANCHO // 2 - box_w // 2
        box_y = ALTO // 2 - box_h // 2

        _panel_neon(box_x - 10, box_y - 10, box_w + 20, box_h + 20,
                    color=(0, 160, 220), alpha=40)

        cursor = "|" if (tick // 20) % 2 == 0 else ""
        texto_render = fuente_input.render(nombre + cursor, True, (0, 230, 200))
        ventana.blit(texto_render,
                     texto_render.get_rect(center=(ANCHO // 2, ALTO // 2)))

        mostrar_texto("Maximo 15 caracteres", 18, (80, 120, 110),
                      ANCHO // 2, ALTO // 2 + 55)

        _linea_neon(ALTO // 2 + 90)
        color_enter = (0, 255, 180) if nombre.strip() else (80, 100, 90)
        mostrar_texto("ENTER para continuar", 22, color_enter,
                      ANCHO // 2, ALTO // 2 + 115)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and nombre.strip():
                    reproducir("boton")
                    return nombre.strip()

                elif event.key == pygame.K_BACKSPACE:
                    nombre = nombre[:-1]

                else:
                    if len(nombre) < 15 and event.unicode.isalnum():
                        nombre += event.unicode


# ══════════════════════════════════════════════════════════════════════
#  PANTALLA TUTORIAL
# ══════════════════════════════════════════════════════════════════════

def pantalla_tutorial(fondo=None):
    if fondo is None:
        fondo = _FondoMenu()
    tick = 0

    controles = [
        ("W  /  Arriba",   "Mover hacia arriba"),
        ("S  /  Abajo",    "Mover hacia abajo"),
        ("A  /  Izq",      "Mover hacia la izquierda"),
        ("D  /  Der",      "Mover hacia la derecha"),
        ("ESC",            "Pausar el juego"),
    ]
    reglas = [
        "Recoge la capsula espacial flotante",
        "Llevala a la estacion destino",
        "Evita asteroides y naves enemigas",
        "Cada X entregas aparecen mas enemigos",
    ]

    pagina = 0

    while True:
        fondo.update()
        fondo.draw(ventana)
        tick += 1

        _titulo("Tutorial", ALTO // 2 - 230, tick)
        _linea_neon(ALTO // 2 - 195)

        tabs = ["Controles", "Reglas"]
        for i, tab in enumerate(tabs):
            color = (0, 255, 180) if i == pagina else (80, 120, 110)
            borde = (0, 200, 140) if i == pagina else (40, 70, 60)
            tab_x = ANCHO // 2 - 100 + i * 200
            tab_s = pygame.Surface((160, 34), pygame.SRCALPHA)
            tab_s.fill((0, 150, 110, 40) if i == pagina else (0, 0, 0, 20))
            pygame.draw.rect(tab_s, (*borde, 200), (0, 0, 160, 34), 2, border_radius=6)
            ventana.blit(tab_s, (tab_x - 80, ALTO // 2 - 180))
            mostrar_texto(tab, 20, color, tab_x, ALTO // 2 - 163)

        panel_y = ALTO // 2 - 140
        _panel_neon(ANCHO // 2 - 230, panel_y, 460, 295, alpha=40)

        if pagina == 0:
            for i, (tecla, accion) in enumerate(controles):
                y = panel_y + 35 + i * 50
                k_s = pygame.Surface((120, 34), pygame.SRCALPHA)
                k_s.fill((0, 180, 140, 50))
                pygame.draw.rect(k_s, (0, 200, 160, 180), (0, 0, 120, 34), 1, border_radius=5)
                ventana.blit(k_s, (ANCHO // 2 - 215, y - 17))
                mostrar_texto(tecla, 19, (0, 240, 190), ANCHO // 2 - 155, y)
                mostrar_texto(accion, 21, (180, 220, 210), ANCHO // 2 + 70, y)
        else:
            for i, regla in enumerate(reglas):
                y = panel_y + 50 + i * 64
                mostrar_texto(f">>  {regla}", 21, (180, 230, 210), ANCHO // 2, y)

        _linea_neon(ALTO // 2 + 168)
        mostrar_texto("A/D o flechas para cambiar pagina  |  ESC para volver",
                      18, (80, 140, 120), ANCHO // 2, ALTO // 2 + 190)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_a, pygame.K_LEFT):
                    pagina = (pagina - 1) % 2
                    reproducir("boton")

                elif event.key in (pygame.K_d, pygame.K_RIGHT):
                    pagina = (pagina + 1) % 2
                    reproducir("boton")

                elif event.key == pygame.K_ESCAPE:
                    reproducir("boton")
                    return


# ══════════════════════════════════════════════════════════════════════
#  PANTALLA PUNTAJES
# ══════════════════════════════════════════════════════════════════════

def pantalla_puntajes(limit=10):
    fondo = _FondoMenu()
    dificultad_id = 1
    dificultades = {1: "Facil", 2: "Medio", 3: "Dificil"}
    tick = 0

    while True:
        fondo.update()
        fondo.draw(ventana)
        tick += 1

        puntajes = obtener_mejores_puntajes(dificultad_id, limit)

        _titulo("Mejores Puntajes", 55, tick)
        _linea_neon(95)

        for i, (did, nombre_d) in enumerate(dificultades.items()):
            color = (0, 255, 180) if did == dificultad_id else (80, 120, 110)
            borde = (0, 200, 140) if did == dificultad_id else (40, 70, 60)
            tab_x = ANCHO // 2 - 160 + (i * 160)
            tab_s = pygame.Surface((140, 32), pygame.SRCALPHA)
            tab_s.fill((0, 150, 110, 40) if did == dificultad_id else (0, 0, 0, 20))
            pygame.draw.rect(tab_s, (*borde, 200), (0, 0, 140, 32), 2, border_radius=6)
            ventana.blit(tab_s, (tab_x - 70, 105))
            mostrar_texto(nombre_d, 20, color, tab_x, 121)

        _panel_neon(ANCHO // 2 - 240, 148, 480, 360, alpha=40)

        if not puntajes:
            mostrar_texto("No hay registros aun.", 26, (120, 160, 150),
                          ANCHO // 2, ALTO // 2)
        else:
            for i, (nombre, puntos, fecha, _) in enumerate(puntajes, 1):
                y = 175 + (i - 1) * 34
                if y > 490:
                    break
                fecha_str = str(fecha).split(" ")[0] if fecha else ""
                medal = ["1.", "2.", "3."][i - 1] if i <= 3 else f"{i}."
                color_fila = (255, 215, 80) if i == 1 else \
                             (200, 200, 210) if i == 2 else \
                             (180, 130, 80) if i == 3 else (160, 190, 180)
                linea = f"{medal}  {nombre:<12} {puntos:>5} pts   {fecha_str}"
                mostrar_texto(linea, 22, color_fila, ANCHO // 2, y)

        _linea_neon(515)
        mostrar_texto("A/D o flechas para cambiar dificultad  |  ESC para volver",
                      18, (80, 140, 120), ANCHO // 2, ALTO - 50)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_a, pygame.K_LEFT):
                    dificultad_id = (dificultad_id - 2) % 3 + 1
                    reproducir("boton")

                elif event.key in (pygame.K_d, pygame.K_RIGHT):
                    dificultad_id = dificultad_id % 3 + 1
                    reproducir("boton")

                elif event.key == pygame.K_ESCAPE:
                    reproducir("boton")
                    return


# ══════════════════════════════════════════════════════════════════════
#  PANTALLA PAUSA
# ══════════════════════════════════════════════════════════════════════

def pantalla_pausa(ventana_snapshot):
    overlay = pygame.Surface((ANCHO, ALTO), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 170))
    tick = 0
    seleccion = 0
    opciones = ["Reanudar", "Reiniciar"]
    colores_opcion = [(0, 220, 120), (220, 80, 80)]

    while True:
        tick += 1
        ventana.blit(ventana_snapshot, (0, 0))
        ventana.blit(overlay, (0, 0))

        pulso = int(200 + 55 * math.sin(tick * 0.06))
        f_titulo = _fuente(58)
        s = f_titulo.render("PAUSA", True, (0, pulso, int(pulso * 0.7)))
        ventana.blit(s, s.get_rect(center=(ANCHO // 2, ALTO // 2 - 110)))

        _linea_neon(ALTO // 2 - 75)
        _panel_neon(ANCHO // 2 - 160, ALTO // 2 - 60, 320, 140, alpha=50)

        for i, opcion in enumerate(opciones):
            y = ALTO // 2 - 20 + i * 65
            color = colores_opcion[i] if i == seleccion else (130, 150, 140)
            tamaño = 38 if i == seleccion else 28
            prefijo = ">>  " if i == seleccion else "    "
            mostrar_texto(f"{prefijo}{opcion}", tamaño, color, ANCHO // 2, y)

        _linea_neon(ALTO // 2 + 100)
        mostrar_texto("W/S o flechas para mover  |  ENTER para confirmar  |  ESC para reanudar",
                      17, (80, 130, 110), ANCHO // 2, ALTO // 2 + 125)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_w, pygame.K_UP):
                    seleccion = (seleccion - 1) % len(opciones)
                    reproducir("boton")

                elif event.key in (pygame.K_s, pygame.K_DOWN):
                    seleccion = (seleccion + 1) % len(opciones)
                    reproducir("boton")

                elif event.key == pygame.K_RETURN:
                    reproducir("boton")
                    return "reanudar" if seleccion == 0 else "reiniciar"

                elif event.key == pygame.K_ESCAPE:
                    reproducir("boton")
                    return "reanudar"


# ══════════════════════════════════════════════════════════════════════
#  PANTALLA GAME OVER
# ══════════════════════════════════════════════════════════════════════

def pantalla_game_over(puntaje):
    fondo = _FondoMenu()
    tick = 0
    seleccion = 0
    opciones = ["Reintentar", "Menu", "Salir"]

    while True:
        fondo.update()
        fondo.draw(ventana)
        tick += 1

        pulso = int(180 + 75 * abs(math.sin(tick * 0.05)))
        f_go = _fuente(62)
        s = f_go.render("GAME OVER", True, (pulso, 20, 20))
        ventana.blit(s, s.get_rect(center=(ANCHO // 2, ALTO // 2 - 140)))

        mostrar_texto("Puntaje final", 24, (180, 180, 180),
                      ANCHO // 2, ALTO // 2 - 60)

        f_pts = _fuente(52)
        s_pts = f_pts.render(str(puntaje), True, (255, 200, 50))
        ventana.blit(s_pts, s_pts.get_rect(center=(ANCHO // 2, ALTO // 2 - 10)))

        for i, opcion in enumerate(opciones):
            y = ALTO // 2 + 60 + i * 50
            if i == seleccion:
                mostrar_texto(f">> {opcion}", 32, (0, 255, 180), ANCHO // 2, y)
            else:
                mostrar_texto(opcion, 26, (120, 140, 130), ANCHO // 2, y)

        mostrar_texto("W/S o flechas para mover | ENTER para elegir",
                      18, (100, 120, 110), ANCHO // 2, ALTO - 40)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "salir"

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_w, pygame.K_UP):
                    seleccion = (seleccion - 1) % 3
                    reproducir("boton")

                elif event.key in (pygame.K_s, pygame.K_DOWN):
                    seleccion = (seleccion + 1) % 3
                    reproducir("boton")

                elif event.key == pygame.K_RETURN:
                    reproducir("boton")
                    if seleccion == 0:
                        return "reiniciar"
                    elif seleccion == 1:
                        return "menu"
                    elif seleccion == 2:
                        return "salir"


# ══════════════════════════════════════════════════════════════════════
#  PANTALLA CONFIGURACION
# ══════════════════════════════════════════════════════════════════════

def pantalla_configuracion():
    fondo = _FondoMenu()
    tick = 0
    pagina = 0  # 0 = Sonido, 1 = Controles
    seleccion = 0
    esperando_rebind = False
    control_pendiente = None

    opciones_sonido = ["Volumen FX", "Volumen Música", "Volver"]
    opciones_controles = ["Arriba", "Abajo", "Izquierda", "Derecha", "Volver"]

    while True:
        fondo.update()
        fondo.draw(ventana)
        tick += 1

        _titulo("Configuracion", ALTO // 2 - 230, tick)
        _linea_neon(ALTO // 2 - 195)

        # --- DIBUJO DE PESTAÑAS (TABS) ---
        tabs = ["Sonido", "Controles"]
        for i, tab in enumerate(tabs):
            # Brilla más si la página está activa Y si el cursor está en las pestañas (seleccion == -1)
            esta_en_tabs = (seleccion == -1 and i == pagina)
            
            color = (0, 255, 255) if esta_en_tabs else ((0, 255, 180) if i == pagina else (80, 120, 110))
            borde = (200, 255, 255) if esta_en_tabs else ((0, 200, 140) if i == pagina else (40, 70, 60))
            
            tab_x = ANCHO // 2 - 100 + i * 200
            tab_s = pygame.Surface((160, 34), pygame.SRCALPHA)
            
            # Fondo del tab más brillante si está seleccionado
            alfa_fondo = 100 if esta_en_tabs else (40 if i == pagina else 20)
            tab_s.fill((0, 200, 180, alfa_fondo))
            
            pygame.draw.rect(tab_s, (*borde, 200), (0, 0, 160, 34), 2, border_radius=6)
            ventana.blit(tab_s, (tab_x - 80, ALTO // 2 - 180))
            mostrar_texto(tab, 20, color, tab_x, ALTO // 2 - 163)

        panel_y = ALTO // 2 - 140
        _panel_neon(ANCHO // 2 - 240, panel_y, 480, 300, alpha=40)

        # --- CONTENIDO SEGÚN PÁGINA ---
        if pagina == 0:
            mostrar_texto("Usa W/S para mover, A/D para cambiar volumen", 18, (160, 200, 180),
                          ANCHO // 2, panel_y + 25)

            fx_y, music_y, volver_y = panel_y + 85, panel_y + 165, panel_y + 245
            for i, op in enumerate(opciones_sonido):
                y = [fx_y, music_y, volver_y][i]
                color = (0, 255, 180) if i == seleccion else (160, 180, 170)
                texto = f">> {op}" if i == seleccion else op
                mostrar_texto(texto, 28 if i == seleccion else 24, color, ANCHO // 2 - 140, y)

            _dibujar_barra(ANCHO // 2 - 10, fx_y - 12, 210, 22, CONFIG["volumen_fx"], (0, 220, 100))
            _dibujar_barra(ANCHO // 2 - 10, music_y - 12, 210, 22, CONFIG["volumen_music"], (220, 200, 0))
            mostrar_texto(f"{int(CONFIG['volumen_fx'] * 100)}%", 18, BLANCO, ANCHO // 2 + 120, fx_y)
            mostrar_texto(f"{int(CONFIG['volumen_music'] * 100)}%", 18, BLANCO, ANCHO // 2 + 120, music_y)

        else:
            mostrar_texto("Enter para cambiar tecla | Tab o Arriba para pestañas", 18, (160, 200, 180),
                          ANCHO // 2, panel_y + 25)
            for i, op in enumerate(opciones_controles):
                y = panel_y + 70 + i * 45
                color = (0, 255, 180) if i == seleccion else (160, 180, 170)
                if i < 4:
                    key_actual = CONFIG["controles"][["arriba", "abajo", "izquierda", "derecha"][i]]
                    texto = f"{op:<12} : {_nombre_tecla(key_actual)}"
                else: texto = op
                
                txt_final = f">> {texto}" if i == seleccion else texto
                mostrar_texto(txt_final, 26 if i == seleccion else 22, color, ANCHO // 2, y)

            if esperando_rebind and control_pendiente is not None:
                mostrar_texto("Presiona una tecla nueva...", 22, (255, 255, 100), ANCHO // 2, panel_y + 255)

        _linea_neon(ALTO // 2 + 160)
        mostrar_texto("W/S para navegar | A/D para volumen o cambiar pestaña", 18, (80, 140, 120),
                      ANCHO // 2, ALTO // 2 + 185)

        pygame.display.flip()

        # --- LÓGICA DE EVENTOS ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if esperando_rebind:
                if event.type == pygame.KEYDOWN:
                    if event.key != pygame.K_ESCAPE:
                        keys = ["arriba", "abajo", "izquierda", "derecha"]
                        CONFIG["controles"][keys[control_pendiente]] = event.key
                    esperando_rebind = False
                    control_pendiente = None
                    reproducir("boton")
                continue

            if event.type == pygame.KEYDOWN:
                cant_opciones = len(opciones_sonido) if pagina == 0 else len(opciones_controles)

                if event.key in (pygame.K_w, pygame.K_UP):
                    seleccion -= 1
                    if seleccion < -1: seleccion = cant_opciones - 1
                    reproducir("boton")
                elif event.key in (pygame.K_s, pygame.K_DOWN):
                    seleccion += 1
                    if seleccion >= cant_opciones: seleccion = -1
                    reproducir("boton")
                elif event.key == pygame.K_TAB:
                    pagina = (pagina + 1) % 2
                    seleccion = -1 # Salta directo a la pestaña
                    reproducir("boton")
                elif event.key == pygame.K_ESCAPE:
                    reproducir("boton")
                    return

                # Acciones horizontales (A/D)
                if seleccion == -1: # Estamos en las pestañas
                    if event.key in (pygame.K_a, pygame.K_LEFT, pygame.K_d, pygame.K_RIGHT):
                        pagina = 1 - pagina
                        reproducir("boton")
                elif pagina == 0: # Estamos en Sonido
                    if event.key in (pygame.K_a, pygame.K_LEFT):
                        if seleccion == 0: CONFIG["volumen_fx"] = max(0.0, CONFIG["volumen_fx"] - 0.1)
                        elif seleccion == 1: CONFIG["volumen_music"] = max(0.0, CONFIG["volumen_music"] - 0.1)
                        actualizar_volumen()
                        pygame.mixer.music.set_volume(CONFIG["volumen_music"])
                        reproducir("boton")
                    elif event.key in (pygame.K_d, pygame.K_RIGHT):
                        if seleccion == 0: CONFIG["volumen_fx"] = min(1.0, CONFIG["volumen_fx"] + 0.1)
                        elif seleccion == 1: CONFIG["volumen_music"] = min(1.0, CONFIG["volumen_music"] + 0.1)
                        actualizar_volumen()
                        pygame.mixer.music.set_volume(CONFIG["volumen_music"])
                        reproducir("boton")
                
                if event.key == pygame.K_RETURN and seleccion >= 0:
                    reproducir("boton")
                    if pagina == 0 and seleccion == 2: return # Volver
                    if pagina == 1:
                        if seleccion < 4:
                            esperando_rebind = True
                            control_pendiente = seleccion
                        else: return # Volver