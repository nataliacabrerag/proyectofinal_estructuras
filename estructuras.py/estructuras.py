import random
import os


class Jugador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.pos = 0
        self.ayudas = {"50/50": True, "Llamar": True, "Público": True}

    def mover(self, pasos):
        self.pos += pasos
        if self.pos > 99:
            self.pos = 99

    def set_posicion(self, nueva_pos):
        self.pos = nueva_pos


def cargar_preguntas(nombre_archivo="preguntas.txt"):
    """Lee preguntas desde un archivo de texto flexible (tolera espacios y líneas vacías)"""
    preguntas = []
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as f:
            contenido = [linea.strip() for linea in f.readlines() if linea.strip()]
            # Divide en bloques de 6 líneas (1 pregunta + 4 opciones + 1 respuesta)
            for i in range(0, len(contenido), 6):
                bloque = contenido[i:i+6]
                if len(bloque) == 6:
                    preguntas.append({
                        "pregunta": bloque[0],
                        "opciones": bloque[1:5],
                        "respuesta_correcta": bloque[5].strip().upper()
                    })
    except FileNotFoundError:
        print(" No se encontró el archivo de preguntas. Crea 'preguntas.txt' en la misma carpeta.")
        return []

    if not preguntas:
        print(" No se pudieron cargar preguntas. Revisa el formato del archivo 'preguntas.txt'.")
    return preguntas


def guardar_resultado(nombre_ganador):
    """Guarda el ganador en un archivo de historial"""
    try:
        with open("historial.txt", "r", encoding="utf-8") as f:
            partidas = len(f.readlines()) + 1
    except FileNotFoundError:
        partidas = 1

    with open("historial.txt", "a", encoding="utf-8") as f:
        f.write(f"Partida {partidas}: Ganador - {nombre_ganador}\n")


def usar_ayuda(jugador, pregunta):
    """Permite usar una ayuda tipo '50/50', 'Llamar' o 'Público'"""
    print("\n Ayudas disponibles:")
    for ayuda, disponible in jugador.ayudas.items():
        estado = "Disponible" if disponible else "No disponible "
        print(f" - {ayuda}: {estado}")

    eleccion = input("¿Quieres usar una ayuda? (escribe el nombre o ENTER para omitir): ").capitalize()
    if eleccion == "":
        return pregunta["opciones"]

    if eleccion not in jugador.ayudas or not jugador.ayudas[eleccion]:
        print(" Ayuda no disponible.")
        return pregunta["opciones"]

    jugador.ayudas[eleccion] = False

    if eleccion == "50/50":
        correct = pregunta["respuesta_correcta"]
        opciones = [o for o in pregunta["opciones"] if not o.startswith(correct)]
        eliminar = random.sample(opciones, 2)
        nuevas_opciones = [o for o in pregunta["opciones"] if o not in eliminar]
        print("🔹 Se eliminaron dos opciones incorrectas.")
        return nuevas_opciones

    elif eleccion == "Llamar":
        print(" Tu amigo cree que la respuesta correcta es:", pregunta["respuesta_correcta"])
    elif eleccion == "Público":
        print(" El público vota mayoritariamente por:", pregunta["respuesta_correcta"])

    return pregunta["opciones"]


def hacer_pregunta(jugador, preguntas):
    """Selecciona una pregunta del archivo y verifica si es correcta"""
    if not preguntas:
        print(" No hay preguntas cargadas.")
        return False

    # Elegir una pregunta al azar
    pregunta = random.choice(preguntas)
    print("\n Pregunta:")
    print(pregunta["pregunta"])


    for opcion in pregunta["opciones"]:
        print(opcion)

    usar = input("\n¿Quieres usar una ayuda? (s/n): ").lower()
    if usar == "s":
        opciones_mostradas = usar_ayuda(jugador, pregunta)
    else:
        opciones_mostradas = pregunta["opciones"]

    print("\nOpciones disponibles:")
    for opcion in opciones_mostradas:
        print(opcion)

    respuesta = input("Tu respuesta (A/B/C/D): ").upper()

    if respuesta == pregunta["respuesta_correcta"]:
        print(" ¡Correcto! Puedes avanzar.")
        return True
    else:
        print(f" Incorrecto. La respuesta era {pregunta['respuesta_correcta']}.")
        return False


def guardar_puntaje(jugadores, nombre_archivo="puntajes.txt"):
    try:
        with open(nombre_archivo, "a", encoding="utf-8") as f:
            f.write("\n=== Nueva Partida ===\n")
            for jugador in jugadores:
                f.write(f"{jugador.nombre}: {jugador.pos + 1} puntos\n")
        print(" Puntajes guardados correctamente en 'puntajes.txt'")
    except Exception as e:
        print(f" No se pudieron guardar los puntajes: {e}")


def main():
    jugadores = []
    nombre1 = input("Nombre del Jugador 1: ")
    nombre2 = input("Nombre del Jugador 2: ")

    jugadores.append(Jugador(nombre1))
    jugadores.append(Jugador(nombre2))

    preguntas = cargar_preguntas()
    if not preguntas:
        print("No hay preguntas cargadas. Saliendo...")
        return

    turno = 0
    juego_activo = True

    while juego_activo:
        jugador = jugadores[turno]
        input(f"\nTurno de {jugador.nombre} (presiona ENTER para tirar el dado)")
        dado = random.randint(1, 6)
        print(f"{jugador.nombre} sacó un {dado}")

        if hacer_pregunta(jugador, preguntas):
            jugador.mover(dado)
        else:
            print(f"{jugador.nombre} no avanza esta vez.")

        casilla = jugador.pos + 1
        print(f"{jugador.nombre} está en la casilla {casilla}")

        if jugador.pos == 99:
            print(f"\n {jugador.nombre} ganó la partida")
            guardar_resultado(jugador.nombre)
            guardar_puntaje(jugadores)  
            juego_activo = False
        else:
            turno = (turno + 1) % len(jugadores)


if __name__ == "__main__":
    main()