usuario = input("ingrese el usuario: ")
contraseña = input("ingrese la contraseña: ")

if usuario == "admin" and contraseña == "1234":
    print("acceso permitido")
else:
    print("usuario o contraseña incorrectos")