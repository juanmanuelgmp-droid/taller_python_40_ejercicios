numero_tabla = int(input("ingrese el numero de la tabla: "))

for contador in range(1, 11):
    resultado = numero_tabla * contador
    print(numero_tabla, "x", contador, "=", resultado)