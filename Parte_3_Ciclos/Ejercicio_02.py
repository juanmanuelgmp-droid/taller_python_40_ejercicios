numero_limite = int(input("ingrese el numero limite: "))

for contador in range(1, numero_limite + 1):
    if contador % 2 == 0:
        print(contador)