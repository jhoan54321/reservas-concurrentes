# Sistema de Reservas Concurrente

## Problema
Simular un sistema donde 50 usuarios intentan reservar 10 asientos al mismo tiempo.

---

## Solución sin Lock
No se usa sincronización.

**Resultado:**
- Puede haber errores
- Asientos negativos
- Condición de carrera

---

## Solución con Lock
Se usa `threading.Lock()`.

**Resultado:**
- No hay errores
- Acceso controlado
- Correcto funcionamiento

---

## Solución con Semáforo
Se usa `threading.Semaphore(3)`.

**Resultado:**
- Máximo 3 accesos simultáneos
- Control parcial de concurrencia

---

## Comparación

| Método     | Seguro | Concurrencia | Problema |
|-----------|--------|-------------|----------|
| Sin Lock  | No     | Alta        | Race condition |
| Con Lock  | Sí     | Baja        | Ninguno |
| Semáforo  | Parcial| Media       | Posibles errores |

---

## Ejecución

```bash
python sin_lock.py
python ConLock.py
python Semaforo.py 
