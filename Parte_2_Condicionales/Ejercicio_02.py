numero_1 = int(input("ingrese el primer numero: "))
numero_2 = int(input("ingrese el segundo numero: "))
numero_3 = int(input("ingrese el tercer numero: "))

if numero_1 >= numero_2 and numero_1 >= numero_3:
    print("el numero mayor es:", numero_1)
elif numero_2 >= numero_1 and numero_2 >= numero_3:
    print("el numero mayor es:", numero_2)
else:
    print("el numero mayor es:", numero_3)