cantidad_calificaciones = int(input("ingrese la cantidad de calificaciones: "))
lista_calificaciones = []

for i in range(cantidad_calificaciones):
    calificacion = float(input("ingrese la calificacion del estudiante: "))
    lista_calificaciones.append(calificacion)

suma_calificaciones = 0
for calificacion in lista_calificaciones:
    suma_calificaciones = suma_calificaciones + calificacion

promedio = suma_calificaciones / len(lista_calificaciones)

print("el promedio final de las calificaciones es:", promedio)