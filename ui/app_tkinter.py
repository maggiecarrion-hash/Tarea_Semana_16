import tkinter as tk
from tkinter import messagebox
from servicios.tarea_servicio import TareaServicio

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas - Semana 16")
        self.root.geometry("400x400")
        self.servicio = TareaServicio()

        self.entrada = tk.Entry(root, font=("Arial", 12))
        self.entrada.pack(pady=10, padx=10, fill=tk.X)
        self.entrada.focus_set()

        self.lista_ui = tk.Listbox(root, font=("Arial", 11))
        self.lista_ui.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        self.root.bind('<Return>', lambda e: self.añadir())
        self.root.bind('<c>', lambda e: self.completar())
        self.root.bind('<Delete>', lambda e: self.eliminar())
        self.root.bind('<Escape>', lambda e: self.root.destroy())

        self.actualizar()

    def añadir(self):
        if self.servicio.añadir_tarea(self.entrada.get()):
            self.entrada.delete(0, tk.END)
            self.actualizar()

    def completar(self):
        try:
            indice = self.lista_ui.curselection()[0]
            self.servicio.marcar_completada(indice)
            self.actualizar()
        except IndexError:
            messagebox.showwarning("Aviso", "Selecciona una tarea")

    def eliminar(self):
        try:
            indice = self.lista_ui.curselection()[0]
            self.servicio.eliminar_tarea(indice)
            self.actualizar()
        except IndexError:
            pass

    def actualizar(self):
        self.lista_ui.delete(0, tk.END)
        for t in self.servicio.obtener_todas():
            self.lista_ui.insert(tk.END, str(t))

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()