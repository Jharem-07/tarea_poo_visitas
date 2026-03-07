class Libro:
    def __init__(self, id_libro, titulo, autor, categoria):
        self.id_libro = id_libro
        self.titulo = titulo
        self.autor = autor
        self.categoria = categoria
        self.disponible = True

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"{self.id_libro} - {self.titulo} | {self.autor} | {self.categoria} | {estado}"