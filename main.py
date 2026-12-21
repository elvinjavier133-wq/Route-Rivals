"""Punto de entrada de RouteRivals.

Por ahora solo abre una ventana vacía de Ursina para comprobar que la
instalación funciona. Aquí se conectarán core/, world/ y ui/.
"""
from ursina import Ursina


def main():
    app = Ursina(title="RouteRivals")
    app.run()


if __name__ == "__main__":
    main()
