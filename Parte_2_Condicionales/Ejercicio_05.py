valor_compra = int(input("ingrese el valor de la compra: "))

if valor_compra > 500000:
    descuento = int(valor_compra * 0.10)
else:
    descuento = 0

total_pagar = valor_compra - descuento

print("el descuento es:", descuento)
print("el total a pagar es:", total_pagar)