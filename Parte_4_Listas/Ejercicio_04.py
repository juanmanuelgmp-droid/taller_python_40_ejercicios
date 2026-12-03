cantidad_numeros = int(input("ingrese la cantidad de numeros que desea ingresar: "))
lista_numeros = []

for i in range(cantidad_numeros):
    numero = int(input("ingrese un numero entero: "))
    lista_numeros.append(numero)

numero_buscar = int(input("ingrese el numero que desea buscar: "))
posicion = -1

for i in range(len(lista_numeros)):
    if lista_numeros[i] == numero_buscar:
        posicion = i
        break

if posicion != -1:
    print("el numero", numero_buscar, "fue encontrado en la posicion:", posicion)
else:
    print("el numero", numero_buscar, "no fue encontrado")