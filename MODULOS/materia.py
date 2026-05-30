class materia:
    def __init__(self, nombremateria, profesor, calificacion):
        self.nombremateria = nombremateria
        self.profesor = profesor
        self.calificacion = calificacion

    def mostrar_dato(self):
        print("nombremateria:", self.nombremateria)
        print("matricula", self.profesor)
        print("semestre", self.calificacion)
