from services.visita_service import VisitaService
from ui.app_tkinter import AppTkinter

def main():

    service = VisitaService()

    app = AppTkinter(service)

    app.run()


if __name__ == "__main__":
    main()