cantidad_notas = int(input("cuantas notas desea ingresar: "))
suma_notas = 0

for contador in range(cantidad_notas):
    nota = float(input("ingrese la nota: "))
    suma_notas = suma_notas + nota

promedio = suma_notas / cantidad_notas
print("el promedio de las notas es:", promedio)