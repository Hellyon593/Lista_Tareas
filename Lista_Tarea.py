import tkinter as tk
from tkinter import messagebox
# Configuración básica de la ventana
class ListaTareasApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Lista de Tareas")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        # lista de tareas con estado
        self.tareas = []

        self.crear_interfaz()
        self.configurar_eventos()

    def crear_interfaz(self):
        # Frame superior: entrada y botón agregar
        frame_superior = tk.Frame(self.root)
        frame_superior.pack(pady=10)

        self.entry_tarea = tk.Entry(frame_superior, width=40)
        self.entry_tarea.pack(side=tk.LEFT, padx=5)

        self.btn_agregar = tk.Button(frame_superior, text="Añadir Tarea", command=self.agregar_tarea)
        self.btn_agregar.pack(side=tk.LEFT)

        # Botón vinculado al metodo agregar_tarea
        self.listbox = tk.Listbox(self.root, width=60, height=15, selectmode=tk.SINGLE)
        self.listbox.pack(pady=10)

        # Frame inferior
        frame_inferior = tk.Frame(self.root)
        frame_inferior.pack(pady=10)

        self.btn_completar = tk.Button(frame_inferior, text="Marcar como Completada", command=self.marcar_completada)
        self.btn_completar.pack(side=tk.LEFT, padx=5)

        self.btn_eliminar = tk.Button(frame_inferior, text="Eliminar Tarea", command=self.eliminar_tarea)
        self.btn_eliminar.pack(side=tk.LEFT, padx=5)

    def configurar_eventos(self):
        # Presionar Enter para añadir tarea
        self.entry_tarea.bind("<Return>", lambda event: self.agregar_tarea())

        # Doble clic para marcar como completada
        self.listbox.bind("<Double-Button-1>", lambda event: self.marcar_completada())

    def agregar_tarea(self):
        texto = self.entry_tarea.get().strip()

        if texto == "":
            messagebox.showwarning("Advertencia", "Debe ingresar una tarea.")
            return

        self.tareas.append({"texto": texto, "completada": False})
        self.actualizar_listbox()
        # Limpiar entrada
        self.entry_tarea.delete(0, tk.END)

    def marcar_completada(self):
        seleccion = self.listbox.curselection()

        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione una tarea.")
            return
        # Alternar estado
        index = seleccion[0]
        self.tareas[index]["completada"] = not self.tareas[index]["completada"]

        self.actualizar_listbox()

    def eliminar_tarea(self):
        # Validar selección
        seleccion = self.listbox.curselection()

        if not seleccion:
            messagebox.showwarning("Advertencia", "Seleccione una tarea.")
            return
        # Eliminar del modelo
        index = seleccion[0]
        del self.tareas[index]
        self.actualizar_listbox()

    def actualizar_listbox(self):
        # Sincronizar vista con el modelo
        self.listbox.delete(0, tk.END)

        for i, tarea in enumerate(self.tareas):
            texto = tarea["texto"]

            if tarea["completada"]:
                self.listbox.insert(tk.END, "✔ " + texto)
                self.listbox.itemconfig(i, fg="gray")
            else:
                self.listbox.insert(tk.END, texto)
                self.listbox.itemconfig(i, fg="black")


if __name__ == "__main__":
    root = tk.Tk()
    app = ListaTareasApp(root)
    root.mainloop()