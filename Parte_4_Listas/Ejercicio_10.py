cantidad_productos = int(input("ingrese la cantidad de productos para su lista de compras: "))
lista_compras = []

for i in range(cantidad_productos):
    producto = input("ingrese el nombre del producto: ")
    lista_compras.append(producto)

print("lista completa de compras es:")
for producto in lista_compras:
    print("-", producto)