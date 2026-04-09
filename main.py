from productos import obtener_productos, mostrar_productos
from pedidos import agregar_producto, ver_pedido
from historial import guardar_compra, mostrar_historial

productos = obtener_productos()
pedido = []

while True:
    print("\n===== BIENVENIDO/A A TU TIENDA ARMY =====")
    print("1. Explorar productos disponibles")
    print("2. Añadir producto al carrito")
    print("3. Revisar mi carrito")
    print("4. Finalizar y guardar compra")
    print("5. Consultar historial de compras")
    print("6. Salir")

    opcion = input("¿Qué te gustaría hacer ahora?: ")

    if opcion == "1":
        mostrar_productos(productos)
        agregar_producto(productos, pedido)

    elif opcion == "2":
        mostrar_productos(productos)

    elif opcion == "3":
        ver_pedido(pedido)

    elif opcion == "4":
        guardar_compra(pedido)
        print("Compra guardada")
        pedido.clear()  # limpia el pedido después de guardar

    elif opcion == "5":
        mostrar_historial()

    elif opcion == "6":
        print("Saliendo del sistema...")
        break

    else:
        print("Categoria no existe")