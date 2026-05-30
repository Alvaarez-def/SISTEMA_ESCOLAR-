# son atributos dentro del parentesis
class calificacion:
    def __init__(self, carrera, numgrupo, semestre):
        self.carrera = carrera
        self.numgrupo = numgrupo
        self.semestre = semestre

    def mostrar_dato(self):
        print("carrera:", self.carrera)
        print("numgrupo", self.numgrupo)
        print("semestre", self.semestre)
