import tkinter as tk
from tkinter import ttk, messagebox
from models.visitante import Visitante

class AppTkinter:

    def __init__(self, service):
        self.service = service

        self.root = tk.Tk()
        self.root.title("Sistema de Registro de Visitantes")
        self.root.geometry("500x400")

        tk.Label(self.root, text="Cédula").grid(row=0, column=0, padx=10, pady=5)
        tk.Label(self.root, text="Nombre").grid(row=1, column=0, padx=10, pady=5)
        tk.Label(self.root, text="Motivo").grid(row=2, column=0, padx=10, pady=5)

        self.cedula = tk.Entry(self.root)
        self.nombre = tk.Entry(self.root)
        self.motivo = tk.Entry(self.root)

        self.cedula.grid(row=0, column=1)
        self.nombre.grid(row=1, column=1)
        self.motivo.grid(row=2, column=1)

        tk.Button(self.root, text="Registrar", command=self.registrar).grid(row=3, column=0, pady=10)
        tk.Button(self.root, text="Eliminar", command=self.eliminar).grid(row=3, column=1)
        tk.Button(self.root, text="Limpiar", command=self.limpiar).grid(row=3, column=2)

        self.tabla = ttk.Treeview(self.root, columns=("cedula","nombre","motivo"), show="headings")

        self.tabla.heading("cedula", text="Cédula")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("motivo", text="Motivo")

        self.tabla.grid(row=4, column=0, columnspan=3, padx=10, pady=10)

    def registrar(self):

        cedula = self.cedula.get()
        nombre = self.nombre.get()
        motivo = self.motivo.get()

        if cedula == "" or nombre == "" or motivo == "":
            messagebox.showwarning("Error", "Todos los campos son obligatorios")
            return

        visitante = Visitante(cedula, nombre, motivo)

        self.service.registrar(visitante)

        self.actualizar_tabla()
        self.limpiar()

    def actualizar_tabla(self):

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for i, visita in enumerate(self.service.obtener_visitas()):
            self.tabla.insert("", "end", iid=i, values=(visita.cedula, visita.nombre, visita.motivo))

    def eliminar(self):

        seleccionado = self.tabla.selection()

        if not seleccionado:
            messagebox.showwarning("Error", "Seleccione un visitante")
            return

        index = int(seleccionado[0])

        self.service.eliminar(index)

        self.actualizar_tabla()

    def limpiar(self):

        self.cedula.delete(0, tk.END)
        self.nombre.delete(0, tk.END)
        self.motivo.delete(0, tk.END)

    def run(self):
        self.root.mainloop()