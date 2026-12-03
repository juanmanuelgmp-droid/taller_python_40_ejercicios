cantidad_numeros = int(input("ingrese la cantidad de numeros que desea registrar: "))
lista_numeros = []

for i in range(cantidad_numeros):
    numero = int(input("ingrese un numero entero: "))
    lista_numeros.append(numero)

lista_sin_repetidos = []

for numero in lista_numeros:
    repetido = 0
    for item in lista_sin_repetidos:
        if item == numero:
            repetido = 1
    if repetido == 0:
        lista_sin_repetidos.append(numero)

print("lista final sin elementos repetidos:", lista_sin_repetidos)