segundos = int(input("ingrese los segundos: "))

horas = segundos // 3600
sobrante = segundos % 3600
minutos = sobrante // 60
seg_restantes = sobrante % 60

print(segundos, "los segundos equivalen a:")
print(horas, "hora(s)")
print(minutos, "minuto(s)")
print(seg_restantes, "segundo(s)")