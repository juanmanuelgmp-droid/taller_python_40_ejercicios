cantidad_numeros = int(input("ingrese la cantidad de numeros a ingresar: "))
lista_numeros = []

for i in range(cantidad_numeros):
    numero = int(input("ingrese un numero: "))
    lista_numeros.append(numero)

mayor = lista_numeros[0]
for numero in lista_numeros:
    if numero > mayor:
        mayor = numero

segundo_mayor = lista_numeros[0]
for numero in lista_numeros:
    if numero != mayor:
        segundo_mayor = numero

for numero in lista_numeros:
    if numero > segundo_mayor and numero < mayor:
        segundo_mayor = numero

print("el segundo numero mayor de la lista es:", segundo_mayor)