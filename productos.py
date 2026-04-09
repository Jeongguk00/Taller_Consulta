def obtener_productos():
    return [
        {"nombre": "Gorra BT21", "precio": 20000},
        {"nombre": "Camiseta ARIRANG", "precio": 100000},
        {"nombre": "ARMY BOMB", "precio": 130000},
        {"nombre": "Pantalon Baggy", "precio": 95000}
        
    ]


def mostrar_productos(productos):
    print("\n=== PRODUCTOS ===")
    for p in productos:
        print(p["nombre"], "-", p["precio"])



if __name__ == "__main__":
    productos = obtener_productos()
    mostrar_productos(productos)