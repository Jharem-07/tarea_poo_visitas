import tkinter as tk
from servicios.tarea_servicio import TareaServicio

class AppTkinter:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")

        self.servicio = TareaServicio()

        # Entrada
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)

        # Lista
        self.lista = tk.Listbox(root, width=50)
        self.lista.pack(pady=10)

        # Botones
        tk.Button(root, text="Agregar", command=self.agregar).pack()
        tk.Button(root, text="Completar", command=self.completar).pack()
        tk.Button(root, text="Eliminar", command=self.eliminar).pack()

        # Atajos de teclado
        self.root.bind("<Return>", lambda event: self.agregar())
        self.root.bind("<c>", lambda event: self.completar())
        self.root.bind("<Delete>", lambda event: self.eliminar())
        self.root.bind("<Escape>", lambda event: self.root.quit())

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)
        for tarea in self.servicio.obtener_tareas():
            texto = str(tarea)
            if tarea.completada:
                self.lista.insert(tk.END, texto)
                self.lista.itemconfig(tk.END, fg="green")
            else:
                self.lista.insert(tk.END, texto)

    def agregar(self):
        texto = self.entry.get()
        self.servicio.agregar_tarea(texto)
        self.entry.delete(0, tk.END)
        self.actualizar_lista()

    def completar(self):
        seleccion = self.lista.curselection()
        if seleccion:
            self.servicio.completar_tarea(seleccion[0])
            self.actualizar_lista()

    def eliminar(self):
        seleccion = self.lista.curselection()
        if seleccion:
            self.servicio.eliminar_tarea(seleccion[0])
            self.actualizar_lista()