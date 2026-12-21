# RouteRivals 🚗

Videojuego de conducción en tercera persona sobre una ciudad 3D pequeña. El jugador
planifica en un mapa 2D el orden en que visitará varias casas numeradas y compite
contra una máquina que calcula su propia ruta. Durante el recorrido aparecen
incidencias (accidentes, calles bloqueadas, árboles caídos, congestión, obras) que
obligan a replantear el camino.

Proyecto final de la asignatura de Algoritmos. La ciudad se modela como un **grafo**
y se aplican dos técnicas:

- **Backtracking**: buscar el orden de entregas de menor costo.
- **Greedy**: elegir la mejor alternativa local ante una incidencia.

## Requisitos

- Python 3.12 (ambos desarrolladores la misma versión; marcar "Add python.exe to PATH" al instalar)
- Git

## Instalación

```bash
git clone https://github.com/<usuario>/RouteRivals.git
cd RouteRivals
py -3.12 -m venv .venv         # Windows (en macOS/Linux: python3.12 -m venv .venv)
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
```

## Ejecución

```bash
python main.py   # juego
pytest           # pruebas (al principio dirá "no tests ran": es normal)
```

## Estructura

| Carpeta / archivo | Contenido | Responsable |
|---|---|---|
| `core/` | Grafo, Greedy, Backtracking, incidencias, estado de partida. **No importa ursina.** | Dev 2 |
| `world/` | Ciudad 3D, vehículo, cámara, obstáculos | Dev 1 |
| `ui/` | Mapa 2D, HUD, resultados | Compartido |
| `data/city.json` | Mapa de la ciudad (fuente única para el grafo y el mundo 3D) | Compartido |
| `assets/` | Modelos y texturas | Dev 1 |
| `tests/` | Pruebas de `core/` | Dev 2 |
| `main.py` | Punto de entrada | Compartido |

## Flujo de trabajo con Git

- `main`: versión estable, solo recibe cambios desde `develop`.
- `develop`: integración.
- `feature/<tarea>`: una rama por tarea, creada desde `develop` y fusionada mediante Pull Request.

Los cambios en `main.py` y `data/city.json` se acuerdan entre ambos antes de hacerlos.
