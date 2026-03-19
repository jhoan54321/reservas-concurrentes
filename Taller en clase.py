import threading

asientos = 10
lock = threading.Lock()

def reservar():
    global asientos
    with lock:
        if asientos > 0:
            print("Reserva realizada")
            asientos -= 1
            print(f"Asientos restantes: {asientos}")
        else:
            print("No hay asientos disponibles")

# Crear múltiples hilos
hilos = []
for i in range(50):
    t = threading.Thread(target=reservar)
    hilos.append(t)
    t.start()

# Esperar a que todos los hilos terminen
for t in hilos:
    t.join()

print("Proceso finalizado")