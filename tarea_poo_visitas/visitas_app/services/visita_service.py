from models.visitante import Visitante

class VisitaService:

    def __init__(self):
        self.visitas = []

    def registrar(self, visitante: Visitante):
        self.visitas.append(visitante)

    def obtener_visitas(self):
        return self.visitas

    def eliminar(self, index):
        if 0 <= index < len(self.visitas):
            del self.visitas[index]