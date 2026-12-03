pesos = int(input("ingrese la cantida de pesos colombianos que quiere convertir: "))

dolares = pesos / 4000
euros = pesos / 4600

print("esa cantidad de pesos colombianos en euros y dolares son:")
print(f"{dolares:.2f} dolares")
print(f"{euros:.2f} euros")