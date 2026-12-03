cantidad_terminos = int(input("cuantos terminos desea ver: "))
primero = 0
segundo = 1

for contador in range(cantidad_terminos):
    print(primero)
    siguiente = primero + segundo
    primero = segundo
    segundo = siguiente
