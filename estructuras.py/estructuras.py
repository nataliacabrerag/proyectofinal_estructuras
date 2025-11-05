import random

class NodoJugador:
    def __init__(self, jugador):
        self.jugador = jugador
        self.siguiente = None

class ListaCircular:
    def __init__(self):
        self.inicio = None
        self.actual = None

    def agregar(self, jugador):
        nuevo = NodoJugador(jugador)
        if not self.inicio:
            self.inicio = nuevo
            nuevo.siguiente = nuevo
        else:
            temp = self.inicio
            while temp.siguiente != self.inicio:
                temp = temp.siguiente
            temp.siguiente = nuevo
            nuevo.siguiente = self.inicio
        if not self.actual:
            self.actual = self.inicio

    def siguiente_turno(self):
        self.actual = self.actual.siguiente
        return self.actual.jugador

    def obtener_todos(self):
        jugadores = []
        if not self.inicio:
            return jugadores
        temp = self.inicio
        while True:
            jugadores.append(temp.jugador)
            temp = temp.siguiente
            if temp == self.inicio:
                break
        return jugadores

class Jugador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.pos = 0

    def mover(self, pasos):
        self.pos += pasos
        if self.pos > 99:
            self.pos = 99

    def set_posicion(self, nueva_pos):
        self.pos = nueva_pos

escaleras = {3: 22, 5: 8, 11: 26, 20: 29, 27: 56, 36: 44, 51: 67, 71: 92}

def guardar_resultado(nombre_ganador):
    try:
        with open("historial.txt", "r", encoding="utf-8") as f:
            partidas = len(f.readlines()) + 1
    except FileNotFoundError:
        partidas = 1

    with open("historial.txt", "a", encoding="utf-8") as f:
        f.write(f"Partida {partidas}: Ganador - {nombre_ganador}\n")

print(" Bienvenido a CyberClimb - Versión Consola")
nombre1 = input("Nombre del Jugador 1: ")
nombre2 = input("Nombre del Jugador 2: ")

jugador1 = Jugador(nombre1)
jugador2 = Jugador(nombre2)

jugadores = ListaCircular()
jugadores.agregar(jugador1)
jugadores.agregar(jugador2)

juego_activo = True

while juego_activo:
    jugador = jugadores.actual.jugador
    input(f"\nTurno de {jugador.nombre} (presiona ENTER para tirar el dado)")
    dado = random.randint(1, 6)
    print(f"{jugador.nombre} sacó un {dado} ")

    jugador.mover(dado)
    casilla = jugador.pos + 1
    print(f"{jugador.nombre} está en la casilla {casilla}")

    # Escaleras
    if casilla in escaleras:
        nueva = escaleras[casilla]
        print(f" ¡Subes por una escalera hasta la casilla {nueva}!")
        jugador.set_posicion(nueva - 1)

    # Comprobación de victoria
    if jugador.pos == 99:
        print(f"\n {jugador.nombre} ganó la partida 