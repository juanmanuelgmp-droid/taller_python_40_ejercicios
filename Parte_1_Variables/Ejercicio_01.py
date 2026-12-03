nombre = input("ingrese su nombre: ")
horas = int(input("ingrese la cantidad de horas trabajadas: "))
pago_hora = int(input("ingrese el valor que le pagan por hora por hora: "))

salario = horas * pago_hora

print("Empleado:", nombre)
print("Horas trabajadas:", horas)
print("Valor por hora: $", pago_hora)
print("Salario total: $", salario)