class profesor:
    def __init__(self, nombremateria, profesor, usuario):
        self.nombremateria = nombremateria
        self.profesor = profesor
        self.usuario = usuario

    def mostrar_dato(self):
        print("nombremateria:", self.nombremateria)
        print("matricula", self.profesor)
        print("usuario", self.usuario)
