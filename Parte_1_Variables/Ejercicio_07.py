precio = int(input("ingrese el precio del producto: "))
porcentaje = int(input("ingrese el porcentaje de descuento: "))

descuento = int(precio * (porcentaje / 100))
precio_final = precio - descuento

print("precio original es:", precio)
print("el precio con el descuento aplicado es:", descuento)
print("precio final del producto es:", precio_final)