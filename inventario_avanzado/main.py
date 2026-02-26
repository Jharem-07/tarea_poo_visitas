from inventario import Inventario
from producto import Producto

def menu():
    print("\n--- SISTEMA DE INVENTARIO ---")
    print("1. Agregar producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto")
    print("5. Mostrar todos")
    print("6. Guardar y salir")

inventario = Inventario()
inventario.cargar_desde_archivo("datos_inventario.json")

while True:
    menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        id_p = input("ID: ")
        nombre = input("Nombre: ")
        cantidad = int(input("Cantidad: "))
        precio = float(input("Precio: "))
        producto = Producto(id_p, nombre, cantidad, precio)
        inventario.agregar_producto(producto)

    elif opcion == "2":
        id_p = input("ID del producto a eliminar: ")
        inventario.eliminar_producto(id_p)

    elif opcion == "3":
        id_p = input("ID del producto: ")
        cantidad = int(input("Nueva cantidad: "))
        precio = float(input("Nuevo precio: "))
        inventario.actualizar_producto(id_p, cantidad, precio)

    elif opcion == "4":
        nombre = input("Nombre a buscar: ")
        resultados = inventario.buscar_por_nombre(nombre)
        for p in resultados:
            print(p)

    elif opcion == "5":
        inventario.mostrar_todos()

    elif opcion == "6":
        inventario.guardar_en_archivo("datos_inventario.json")
        print("Datos guardados. Saliendo...")
        break

    else:
        print("Opción inválida.")