# Repartidor Express

Buenas, este es un proyecto echo por mi, para poder entender y aprender hacerca de python y sus librerias, usa principalmente pygame y sqlite para su funcionamiento, en un futuro estare experimentando con mas librerias segun lo que vaya aprendiendo o implementar motores de videojuegos como lo es godot o unity

##  Cómo Jugar
- **Objetivo**: Recoge paquetes y entrégalos a los clientes para ganar puntos.
- **Dificultades**: Elige entre Fácil, Medio o Difícil para diferentes niveles de desafío.
- **Poderes**: Recoge power-ups como turbo, escudo, imán o invisibilidad para ayudarte.
- **Game Over**: Si chocas con enemigos u obstáculos, pierdes. ¡Intenta superar tu récord!

##  Instalación y Ejecución

### Opción 1: Ejecutable (.exe) - Recomendado para Jugadores
1. Ve a la sección [Releases](https://github.com/tuusuario/RepartidorExpress/releases) de este repositorio.
2. Descarga el archivo `main.exe`.
3. Ejecuta el archivo directamente (no requiere instalación).

### Opción 2: Desde el Código Fuente - Para Desarrolladores
1. Clona este repositorio:
   ```
   git clone https://github.com/tuusuario/RepartidorExpress.git
   cd RepartidorExpress
   ```
2. Instala las dependencias:
   ```
   pip install pygame
   ```
3. Ejecuta el juego:
   ```
   python main.py
   ```

##  Controles
- **Movimiento**: WASD o Flechas del teclado (↑↓←→)
- **Pausa**: ESC
- **Menú**: Navega con flechas y Enter

##  Características
- **Gráficos Arcade**: Fondo animado con estrellas y efectos de partículas.
- **Sonido**: Música de fondo y efectos sonoros para una experiencia inmersiva.
- **Ranking**: Guarda tus puntajes locales en una base de datos SQLite.
- **Dificultades**: 3 niveles con enemigos y obstáculos progresivos.

##  Puntajes
Los puntajes se almacenan localmente en sqlite, en e archivo basedatos.py. 

##  Créditos
- **Desarrollado por**: [Emanuel Torres Torres]
- **Librerías**: Pygame
- **Sonidos**: Efectos y música personalizados
- **Inspiración**: Juegos arcade 

##  Contribuciones
Si quieres mejorar el juego, haz un fork y envía un pull request, Ideas: nuevos power-ups, niveles, o modos multijugador.
Tambien se aceptan sugerencias

