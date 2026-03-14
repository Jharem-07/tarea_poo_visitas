import tkinter as tk
from tkinter import ttk
from servicios.garaje_service import GarajeService

class InterfazGaraje:

    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión de Garaje")

        self.servicio = GarajeService()

        # Campos
        tk.Label(root, text="Placa").grid(row=0, column=0)
        self.entry_placa = tk.Entry(root)
        self.entry_placa.grid(row=0, column=1)

        tk.Label(root, text="Marca").grid(row=1, column=0)
        self.entry_marca = tk.Entry(root)
        self.entry_marca.grid(row=1, column=1)

        tk.Label(root, text="Propietario").grid(row=2, column=0)
        self.entry_prop = tk.Entry(root)
        self.entry_prop.grid(row=2, column=1)

        # Botones
        btn_agregar = tk.Button(root, text="Agregar Vehículo", command=self.agregar_vehiculo)
        btn_agregar.grid(row=3, column=0, columnspan=2, pady=5)

        btn_limpiar = tk.Button(root, text="Limpiar", command=self.limpiar_campos)
        btn_limpiar.grid(row=4, column=0, columnspan=2, pady=5)

        # Tabla
        self.tabla = ttk.Treeview(root, columns=("placa","marca","propietario"), show="headings")
        self.tabla.heading("placa", text="Placa")
        self.tabla.heading("marca", text="Marca")
        self.tabla.heading("propietario", text="Propietario")

        self.tabla.grid(row=5, column=0, columnspan=2, pady=10)

    def agregar_vehiculo(self):
        placa = self.entry_placa.get()
        marca = self.entry_marca.get()
        propietario = self.entry_prop.get()

        if placa and marca and propietario:
            self.servicio.agregar_vehiculo(placa, marca, propietario)
            self.actualizar_tabla()
            self.limpiar_campos()

    def actualizar_tabla(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for v in self.servicio.listar_vehiculos():
            self.tabla.insert("", "end", values=(v.placa, v.marca, v.propietario))

    def limpiar_campos(self):
        self.entry_placa.delete(0, tk.END)
        self.entry_marca.delete(0, tk.END)
        self.entry_prop.delete(0, tk.END)