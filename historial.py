def guardar_compra(pedido):
    with open("historial.txt", "a") as archivo:
        for p in pedido:
            archivo.write(f"{p['nombre']} | {p['cantidad']} | {p['precio']} | {p['total']}\n")


def mostrar_historial():
    print("\n=== HISTORIAL ===")
    try:
        with open("historial.txt", "r") as archivo:
            print(archivo.read())
    except:
        print("No hay historial")