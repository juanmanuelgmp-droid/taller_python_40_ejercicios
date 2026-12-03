numero_1 = float(input("ingrese el primer numero: "))
numero_2 = float(input("ingrese el segundo numero: "))
operacion = input("ingrese la operacion (+, -, *, /): ")

if operacion == "+":
    resultado = numero_1 + numero_2
    print("el resultado de la suma es:", resultado)
elif operacion == "-":
    resultado = numero_1 - numero_2
    print("el resultado de la resta es:", resultado)
elif operacion == "*":
    resultado = numero_1 * numero_2
    print("el resultado de la multiplicacion es:", resultado)
elif operacion == "/":
    if numero_2 != 0:
        resultado = numero_1 / numero_2
        print("el resultado de la division es:", resultado)
    else:
        print("no se puede dividir entre cero")
else:
    print("operacion no valida")