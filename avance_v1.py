# Proyecto: Juego Piedra, Papel o Tijera - Avance 1
# Nombre: Jordy Juiña

print("Bienvenido al juego de Piedra, Papel o Tijera")

# Variables iniciales para controlar el juego
ronda = 1
puntos_usuario = 0
puntos_pc = 0

# Bucle principal para que el juego continue por rondas
while True:
  print("\nRonda numero:", ronda)
  print("Opciones disponibles: piedra, papel, tijera o salir")
  jugada = input("Ingresa tu eleccion: ").lower().strip()

  # Evaluamos la opcion ingresada con condicionales y conectores logicos
  if jugada == "salir":
    print("Saliendo de la partida...")
    break
  elif jugada == "piedra" or jugada == "papel" or jugada == "tijera":
    print("Jugada valida. Elegiste:", jugada)
    print("Computadora: (logica pendiente para el siguiente avance)")
    ronda = ronda + 1
  else:
    print("Opcion no valida. Por favor escribe piedra, papel o tijera.")

print("Programa finalizado en la ronda:", ronda)
