from modelos.tarea import Tarea

class TareaServicio:
    def __init__(self):
        self.tareas = []

    def añadir_tarea(self, descripcion):
        if descripcion.strip():
            nueva = Tarea(descripcion)
            self.tareas.append(nueva)
            return True
        return False

    def marcar_completada(self, indice):
        if 0 <= indice < len(self.tareas):
            self.tareas[indice].marcar_completada()

    def eliminar_tarea(self, indice):
        if 0 <= indice < len(self.tareas):
            self.tareas.pop(indice)

    def obtener_todas(self):
        return self.tareas