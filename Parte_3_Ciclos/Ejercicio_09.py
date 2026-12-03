numero_evaluar = int(input("ingrese un numero: "))
divisores = 0

for contador in range(1, numero_evaluar + 1):
    if numero_evaluar % contador == 0:
        divisores = divisores + 1

if divisores == 2:
    print("el numero", numero_evaluar, "es primo")
else:
    print("el numero", numero_evaluar, "no es primo")
