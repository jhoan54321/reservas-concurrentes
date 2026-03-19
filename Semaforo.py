import threading
import time

asientos = 10
semaforo = threading.Semaphore(3)

def reservar():
    global asientos
    with semaforo:
        if asientos > 0:
            temp = asientos
            time.sleep(0.1)  # simula proceso
            asientos = temp - 1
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