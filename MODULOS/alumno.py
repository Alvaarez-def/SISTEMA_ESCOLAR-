class alumno:
    def __init__(self, nombre, matricula, semestre):
        self.nombre = nombre
        self.matricula = matricula
        self.semestre = semestre

    def mostrar_dato(self):
        print("nombre:", self.nombre)
        print("matricula", self.matricula)
        print("semestre", self.semestre)
