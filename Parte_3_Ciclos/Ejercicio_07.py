numero_limite = int(input("ingrese el numero limite: "))
suma_impares = 0

for contador in range(1, numero_limite + 1):
    if contador % 2 != 0:
        suma_impares = suma_impares + contador

print("la suma de los numeros impares es:", suma_impares)
