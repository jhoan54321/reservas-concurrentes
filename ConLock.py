import threading

asientos = 10
lock = threading.Lock()

def reservar():
    global asientos
    with lock:
        if asientos > 0:
            asientos -= 1
            print(f"Reserva realizada. Asientos restantes: {asientos}")
        else:
            print("No hay asientos disponibles")

hilos = []

for i in range(50):
    t = threading.Thread(target=reservar)
    hilos.append(t)
    t.start()

for t in hilos:
    t.join()

print("Asientos finales:", asientos)