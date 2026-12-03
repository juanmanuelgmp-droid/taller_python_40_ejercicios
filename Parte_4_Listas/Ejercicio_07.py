cantidad_numeros = int(input("ingrese la cantidad de numeros que desea ordenar: "))
lista_numeros = []

for i in range(cantidad_numeros):
    numero = int(input("ingrese un numero: "))
    lista_numeros.append(numero)

for i in range(cantidad_numeros):
    for j in range(cantidad_numeros):
        if lista_numeros[i] < lista_numeros[j]:
            aux = lista_numeros[i]
            lista_numeros[i] = lista_numeros[j]
            lista_numeros[j] = aux

print("la lista ordenada de menor a mayor es:", lista_numeros)