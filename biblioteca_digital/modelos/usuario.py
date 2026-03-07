class Usuario:
    def __init__(self, id_usuario, nombre):
        self.id_usuario = id_usuario
        self.nombre = nombre
        self.libros_prestados = []

    def __str__(self):
        return f"{self.id_usuario} - {self.nombre} | Libros prestados: {len(self.libros_prestados)}"