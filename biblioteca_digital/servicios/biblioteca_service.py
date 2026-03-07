from modelos.libro import Libro
from modelos.usuario import Usuario


class BibliotecaService:

    def __init__(self):
        self.libros = []
        self.usuarios = []

    # Agregar libro
    def agregar_libro(self, id_libro, titulo, autor, categoria):
        libro = Libro(id_libro, titulo, autor, categoria)
        self.libros.append(libro)
        print("Libro agregado correctamente")

    # Eliminar libro
    def eliminar_libro(self, id_libro):
        for libro in self.libros:
            if libro.id_libro == id_libro:
                self.libros.remove(libro)
                print("Libro eliminado")
                return
        print("Libro no encontrado")

    # Registrar usuario
    def registrar_usuario(self, id_usuario, nombre):
        usuario = Usuario(id_usuario, nombre)
        self.usuarios.append(usuario)
        print("Usuario registrado")

    # Prestar libro
    def prestar_libro(self, id_libro, id_usuario):
        libro = next((l for l in self.libros if l.id_libro == id_libro), None)
        usuario = next((u for u in self.usuarios if u.id_usuario == id_usuario), None)

        if libro and usuario:
            if libro.disponible:
                libro.disponible = False
                usuario.libros_prestados.append(libro)
                print("Libro prestado correctamente")
            else:
                print("El libro no está disponible")
        else:
            print("Libro o usuario no encontrado")

    # Devolver libro
    def devolver_libro(self, id_libro, id_usuario):
        usuario = next((u for u in self.usuarios if u.id_usuario == id_usuario), None)

        if usuario:
            for libro in usuario.libros_prestados:
                if libro.id_libro == id_libro:
                    libro.disponible = True
                    usuario.libros_prestados.remove(libro)
                    print("Libro devuelto correctamente")
                    return
        print("No se pudo devolver el libro")

    # Mostrar libros
    def mostrar_libros(self):
        for libro in self.libros:
            print(libro)

    # Mostrar usuarios
    def mostrar_usuarios(self):
        for usuario in self.usuarios:
            print(usuario)