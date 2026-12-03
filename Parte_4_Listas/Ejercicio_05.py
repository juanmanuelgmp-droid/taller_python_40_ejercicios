cantidad_palabras = int(input("ingrese la cantidad de palabras que desea registrar: "))
lista_palabras = []

for i in range(cantidad_palabras):
    palabra = input("ingrese una palabra: ")
    lista_palabras.append(palabra)

print("la lista inversa es:")

for i in range(len(lista_palabras) - 1, -1, -1):
    print("palabra en posicion", i, ":", lista_palabras[i])