numA = int(input("ingrese el numero A: "))
numB = int(input("ingrese el numero B: "))

aux = numA
numA = numB
numB = aux

print("despues del intercambio:")
print("el numero A es:", numA)
print("el numero B es:", numB)