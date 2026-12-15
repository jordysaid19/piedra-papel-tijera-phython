# Proyecto: Juego Piedra, Papel o Tijera - Version Final (Paso 2)
# Nombre: Jordy Juiña

import random

print("Bienvenido al juego de Piedra, Papel o Tijera")

# Lista de opciones validas para la computadora
opciones = ["piedra", "papel", "tijera"]

# Variables para llevar el control de rondas y puntajes
ronda = 1
puntos_usuario = 0
puntos_pc = 0
empates = 0

# Ciclo principal para jugar varias rondas
while True:
  print("\n----------------------------------------")
  print("Ronda numero:", ronda)
  print("Opciones: piedra, papel, tijera o salir")
  jugada = input("Ingresa tu eleccion: ").lower().strip()

  # Si el usuario escribe salir, terminamos el ciclo y mostramos el resumen
  if jugada == "salir":
    print("\n========================================")
    print("PARTIDA FINALIZADA")
    print(
        "Marcador Final -> Usuario:",
        puntos_usuario,
        "| Computadora:",
        puntos_pc,
        "| Empates:",
        empates,
    )

    total_jugadas = puntos_usuario + puntos_pc + empates
    if total_jugadas > 0:
      efectividad = round((puntos_usuario / total_jugadas) * 100, 1)
      print("Efectividad de victorias:", efectividad, "%")

    if puntos_usuario > puntos_pc:
      print("Resultado global: Ganaste la partida.")
    elif puntos_pc > puntos_usuario:
      print("Resultado global: Gano la computadora.")
    else:
      print("Resultado global: Empate global.")
    print("========================================")
    break

  # Validamos si la opcion es correcta usando conectores logicos
  if jugada == "piedra" or jugada == "papel" or jugada == "tijera":
    # La computadora elige una opcion al azar de la lista
    jugada_pc = random.choice(opciones)
    print("Tu elegiste:", jugada)
    print("La computadora eligio:", jugada_pc)

    # Evaluamos quien gana la ronda
    if jugada == jugada_pc:
      print("Resultado: Es un empate.")
      empates = empates + 1
    elif (
        (jugada == "piedra" and jugada_pc == "tijera")
        or (jugada == "papel" and jugada_pc == "piedra")
        or (jugada == "tijera" and jugada_pc == "papel")
    ):
      print("Resultado: Ganaste esta ronda.")
      puntos_usuario = puntos_usuario + 1
    else:
      print("Resultado: Perdiste esta ronda.")
      puntos_pc = puntos_pc + 1

    # Mostramos el marcador parcial y avanzamos de ronda
    print(
        "Marcador -> Usuario:",
        puntos_usuario,
        "| PC:",
        puntos_pc,
        "| Empates:",
        empates,
    )
    ronda = ronda + 1
  else:
    print("Opcion no valida. Por favor escribe piedra, papel o tijera.")


