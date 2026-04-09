def agregar_producto(productos, pedido):
    try:
        opcion = int(input("Elige el número del producto: "))
        cantidad = int(input("Cantidad: "))

        producto = productos[opcion - 1]
        total = producto["precio"] * cantidad

        pedido.append({
            "nombre": producto["nombre"],
            "cantidad": cantidad,
            "precio": producto["precio"],
            "total": total
        })

        print("Producto agregado correctamente")

    except:
        print("Error: opción inválida")


def ver_pedido(pedido):
    print("\n=== TU PEDIDO ===")

    if not pedido:
        print("No hay productos en el pedido")
        return

    total_general = 0

    for p in pedido:
        print(f"{p['nombre']} | Cantidad: {p['cantidad']} | Unitario: {p['precio']} | Total: {p['total']}")
        total_general += p["total"]

    print("TOTAL:", total_general)