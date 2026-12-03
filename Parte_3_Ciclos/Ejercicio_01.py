numero_limite = int(input("ingrese el numero limite: "))
suma = 0

for contador in range(1, numero_limite + 1):
    suma = suma + contador

print("la suma total es:", suma)