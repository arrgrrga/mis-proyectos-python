print("-----Bienvenido al sistema de control de usuarios-----")
nombre = input("Por favor, ingresa tu nombre: ")
apellido = input("Por favor, ingresa tu apellido: ")
edad = int(input("Por favor, ingresa tu edad: "))
if edad >= 18:
    rol = input("Por favor, ingresa tu rol (administrador/editor/usuario): ").lower()

    match rol:
        case "administrador":  
            print("Bienvenido, administrador " + nombre + " " + apellido)
        case "editor":
            print("Bienvenido, editor " + nombre + " " + apellido)  
        case "usuario":
            print("Bienvenido, usuario " + nombre + " " + apellido)
        case _:
            print("Rol no válido. Acceso denegado.")

else:
    print("Acceso denegado.")
