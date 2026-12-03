cantidad_elementos = int(input("ingrese la cantidad de elementos para cada lista: "))
lista_1 = []
lista_2 = []

print("datos de la primera lista:")
for i in range(cantidad_elementos):
    numero = int(input("ingrese un numero para la lista 1: "))
    lista_1.append(numero)

print("datos de la segunda lista:")
for i in range(cantidad_elementos):
    numero = int(input("ingrese un numero para la lista 2: "))
    lista_2.append(numero)

lista_combinada = []

for numero in lista_1:
    lista_combinada.append(numero)

for numero in lista_2:
    lista_combinada.append(numero)

print("lista combinada es:")
for numero in lista_combinada:
    print(numero)