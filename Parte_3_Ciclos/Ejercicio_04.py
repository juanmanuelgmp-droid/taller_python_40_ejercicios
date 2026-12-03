numero_factorial = int(input("ingrese un numero: "))
factorial = 1

for contador in range(1, numero_factorial + 1):
    factorial = factorial * contador

print("el factorial de", numero_factorial, "es:", factorial)