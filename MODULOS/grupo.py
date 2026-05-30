class grupo:
    def __init__(self, carrera, numgrupo, semestre, turno):
        self.carrera = carrera
        self.numgrupo = numgrupo
        self.semestre = semestre
        self.turno = turno

    def mostrar_dato(self):
        print("carrera:", self.carrera)
        print("numgrupo", self.numgrupo)
        print("semestre", self.semestre)
        print("turno", self.turno)
