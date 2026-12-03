cantidad_numeros = int(input("ingrese la cantidad de numeros a ingresar: "))
lista_numeros = []

for i in range(cantidad_numeros):
    numero = int(input("ingrese un numero entero: "))
    lista_numeros.append(numero)

mayor = lista_numeros[0]
menor = lista_numeros[0]

for numero in lista_numeros:
    if numero > mayor:
        mayor = numero
    if numero < menor:
        menor = numero

print("el numero mayor encontrado en la lista es:", mayor)
print("el numero menor encontrado en la lista es:", menor)
