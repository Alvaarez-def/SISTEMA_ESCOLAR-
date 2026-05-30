from MODULOS.alumno import alumno
from MODULOS.calificacion import calificacion
from MODULOS.grupo import grupo
from MODULOS.materia import materia
from MODULOS.profesor import profesor

alumno1 = alumno("juan", "2210", 2)
alumno1.mostrar_dato()
print("---------------------------------------------")

calificacion1 = calificacion("ing.sistemas", 2, 2)
calificacion1.mostrar_dato()
print("---------------------------------------------")

grupo1 = grupo("ing.sistemas", 2, 2, "matutino")
grupo1.mostrar_dato()
print("---------------------------------------------")

materia1 = materia("Calculo Integral", "Diana Hernandez", 8.6)
materia1.mostrar_dato()
print("---------------------------------------------")

profesor1 = profesor("Algebra Lineal", "Alfredo martinez", "@alfredoM.")
profesor1.mostrar_dato()
print("---------------------------------------------")


