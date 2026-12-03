positivos = 0
negativos = 0
numero = int(input("ingrese un numero (ingrese el numero 0 para terminar): "))

while numero != 0:
    if numero > 0:
        positivos = positivos + 1
    else:
        negativos = negativos + 1
    numero = int(input("ingrese otro numero (ingrese el numero 0 para terminar): "))

print("cantidad de positivos:", positivos)
print("cantidad de negativos:", negativos)
