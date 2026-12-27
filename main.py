"""Punto de entrada de RouteRivals.

Demo inicial: ventana 3D con un suelo y un vehiculo provisional.
"""
from ursina import EditorCamera, Entity, Sky, Text, Ursina, Vec2, color, window


def main():
    app = Ursina(title="RouteRivals")

    # Suelo
    Entity(model="plane", scale=(50, 1, 50), color=color.rgb32(70, 120, 70),
           texture="white_cube", texture_scale=(50, 50))

    # Vehiculo provisional (un cubo)
    Entity(model="cube", color=color.azure, scale=(2, 1, 4), y=0.5)

    Sky()
    EditorCamera(rotation_x=8)  # inclinada 8° hacia abajo: suelo, cubo y cielo
    Text("RouteRivals - demo inicial", position=window.top_left + Vec2(0.02, -0.02))

    app.run()


if __name__ == "__main__":
    main()
