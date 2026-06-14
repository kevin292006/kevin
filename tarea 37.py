clave = input("Ingrese una contraseña: ")

if len(clave) > 8 and clave[0].isupper():
    print("Contraseña válida")
else:
    print("Contraseña inválida")