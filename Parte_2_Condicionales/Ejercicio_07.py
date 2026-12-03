nota = float(input("ingrese la nota (0 a 5): "))

if nota >= 4.5 and nota <= 5.0:
    print("su nota es excelente")
elif nota >= 4.0 and nota < 4.5:
    print("su nota es sobresaliente")
elif nota >= 3.0 and nota < 4.0:
    print("su es aceptable")
elif nota >= 0.0 and nota < 3.0:
    print("usted reprobo")
else:
    print("nota no valida")