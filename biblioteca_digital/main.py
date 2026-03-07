from servicios.biblioteca_service import BibliotecaService


biblioteca = BibliotecaService()


while True:

    print("\n--- Biblioteca Digital ---")
    print("1. Agregar libro")
    print("2. Eliminar libro")
    print("3. Registrar usuario")
    print("4. Prestar libro")
    print("5. Devolver libro")
    print("6. Mostrar libros")
    print("7. Mostrar usuarios")
    print("8. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        id_libro = input("ID libro: ")
        titulo = input("Título: ")
        autor = input("Autor: ")
        categoria = input("Categoría: ")
        biblioteca.agregar_libro(id_libro, titulo, autor, categoria)

    elif opcion == "2":
        id_libro = input("ID libro a eliminar: ")
        biblioteca.eliminar_libro(id_libro)

    elif opcion == "3":
        id_usuario = input("ID usuario: ")
        nombre = input("Nombre: ")
        biblioteca.registrar_usuario(id_usuario, nombre)

    elif opcion == "4":
        id_libro = input("ID libro: ")
        id_usuario = input("ID usuario: ")
        biblioteca.prestar_libro(id_libro, id_usuario)

    elif opcion == "5":
        id_libro = input("ID libro: ")
        id_usuario = input("ID usuario: ")
        biblioteca.devolver_libro(id_libro, id_usuario)

    elif opcion == "6":
        biblioteca.mostrar_libros()

    elif opcion == "7":
        biblioteca.mostrar_usuarios()

    elif opcion == "8":
        print("Saliendo del sistema...")
        break

    else:
        print("Opción inválida")