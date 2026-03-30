import tkinter as tk
from tkinter import messagebox
from services.tarea_servicio import TareaServicio


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")

        self.servicio = TareaServicio()

        # Entrada
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)

        # Botones
        frame_btn = tk.Frame(root)
        frame_btn.pack()

        tk.Button(frame_btn, text="Añadir", command=self.agregar).grid(row=0, column=0)
        tk.Button(frame_btn, text="Completar", command=self.completar).grid(row=0, column=1)
        tk.Button(frame_btn, text="Eliminar", command=self.eliminar).grid(row=0, column=2)

        # Lista
        self.lista = tk.Listbox(root, width=50)
        self.lista.pack(pady=10)

        # Evento ENTER
        self.entry.bind("<Return>", lambda event: self.agregar())

        # Evento doble clic
        self.lista.bind("<Double-Button-1>", self.completar_evento)

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)
        for tarea in self.servicio.obtener_tareas():
            texto = tarea.descripcion
            if tarea.completada:
                texto += " ✔"
            self.lista.insert(tk.END, texto)

    def agregar(self):
        texto = self.entry.get()
        if texto:
            self.servicio.agregar_tarea(texto)
            self.entry.delete(0, tk.END)
            self.actualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Ingrese una tarea")

    def eliminar(self):
        seleccion = self.lista.curselection()
        if seleccion:
            self.servicio.eliminar_tarea(seleccion[0])
            self.actualizar_lista()

    def completar(self):
        seleccion = self.lista.curselection()
        if seleccion:
            self.servicio.completar_tarea(seleccion[0])
            self.actualizar_lista()

    def completar_evento(self, event):
        seleccion = self.lista.curselection()
        if seleccion:
            self.servicio.completar_tarea(seleccion[0])
            self.actualizar_lista()