año = int(input("ingrese un anio: "))

if (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):
    print("el año", año, "es año bisiesto")
else:
    print("el año", año, "no es un año bisiesto")