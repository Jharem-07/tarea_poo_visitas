import tkinter as tk
from ui.interfaz import InterfazGaraje

def main():
    root = tk.Tk()
    app = InterfazGaraje(root)
    root.mainloop()

if __name__ == "__main__":
    main()