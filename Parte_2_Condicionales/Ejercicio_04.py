edad = int(input("ingrese la edad de la persona: "))

if edad >= 0 and edad <= 12:
    print("la persona es un niño")
elif edad >= 13 and edad <= 17:
    print("la persona es un adolescente")
elif edad >= 18 and edad <= 59:
    print("la persona es un adulto")
else:
    print("la persona es un adulto mayor")