cantidad_numeros = int(input("ingrese la cantidad de numeros que desea ingresar: "))
lista_numeros = []

for i in range(cantidad_numeros):
    numero = int(input("ingrese un numero entero: "))
    lista_numeros.append(numero)

pares = 0
impares = 0

for numero in lista_numeros:
    if numero % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

print("la cantidad de numeros pares es:", pares)
print("la cantidad de numeros impares es:", impares)
