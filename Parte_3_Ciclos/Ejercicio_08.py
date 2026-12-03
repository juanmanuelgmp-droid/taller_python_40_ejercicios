frase = input("ingrese una palabra o frase: ").lower()
cantidad_vocales = 0

for letra in frase:
    if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u":
        cantidad_vocales = cantidad_vocales + 1

print("la palabra", frase, "contiene", cantidad_vocales, "vocales")
