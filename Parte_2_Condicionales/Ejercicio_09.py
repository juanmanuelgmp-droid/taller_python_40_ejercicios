lado_1 = float(input("ingrese el lado 1: "))
lado_2 = float(input("ingrese el lado 2: "))
lado_3 = float(input("ingrese el lado 3: "))

if lado_1 == lado_2 and lado_2 == lado_3:
    print("el triangulo es equilatero")
elif lado_1 == lado_2 or lado_1 == lado_3 or lado_2 == lado_3:
    print("el triangulo es isosceles")
else:
    print("el triangulo es escaleno")