# tarea_4.py
# Programa para gestionar un CRUD de usuarios usando una lista de diccionarios

def principal():
    # Lista principal para almacenar los usuarios (Nesting de diccionarios en lista)
    usuarios = [] 

    while True:
        # Mostrar menú de opciones
        print("\n--- Sistema de gestión de usuarios ---")
        print("1. Crear usuario")
        print("2. Mostrar usuarios")
        print("3. Buscar usuario")
        print("4. Actualizar usuario")
        print("5. Eliminar usuario")
        print("6. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            # a) Crear usuario
            print("\n-- Crear Usuario --")
            id_usuario = input("Ingrese el ID del usuario: ")
            
            # Validar que el ID no se repita
            existe = any(u['id'] == id_usuario for u in usuarios)
            
            if existe:
                print("Error: Ya existe un usuario registrado con ese ID.")
            else:
                nombre = input("Ingrese el Nombre: ")
                correo = input("Ingrese el Correo electrónico: ")
                edad = input("Ingrese la Edad: ")
                
                # Crear diccionario del nuevo usuario y agregarlo a la lista
                nuevo_usuario = {
                    "id": id_usuario,
                    "nombre": nombre,
                    "correo": correo,
                    "edad": edad
                }
                usuarios.append(nuevo_usuario)
                print("Usuario creado exitosamente.")
                
        elif opcion == '2':
            # b) Mostrar usuarios
            print("\n-- Mostrar Usuarios --")
            # Validar si la lista está vacía
            if len(usuarios) == 0:
                print("Aviso: La lista de usuarios está vacía.")
            else:
                for u in usuarios:
                    print(f"ID: {u['id']} | Nombre: {u['nombre']} | Correo: {u['correo']} | Edad: {u['edad']}")
                    
        elif opcion == '3':
            # c) Buscar usuario
            print("\n-- Buscar Usuario --")
            if len(usuarios) == 0:
                 print("Aviso: La lista de usuarios está vacía. No hay a quién buscar.")
            else:
                id_buscar = input("Ingrese el ID del usuario a buscar: ")
                encontrado = False
                
                for u in usuarios:
                    if u['id'] == id_buscar:
                        print("\nInformación del usuario encontrado:")
                        print(f"ID: {u['id']} | Nombre: {u['nombre']} | Correo: {u['correo']} | Edad: {u['edad']}")
                        encontrado = True
                        break
                        
                if not encontrado:
                    print("Error: El usuario con ese ID no existe.")
                    
        elif opcion == '4':
            # d) Actualizar usuario
            print("\n-- Actualizar Usuario --")
            if len(usuarios) == 0:
                 print("Aviso: La lista de usuarios está vacía.")
            else:
                id_actualizar = input("Ingrese el ID del usuario a actualizar: ")
                encontrado = False
                
                for u in usuarios:
                    if u['id'] == id_actualizar:
                        print("Nota: Deje en blanco el campo si no desea modificarlo.")
                        nuevo_nombre = input(f"Nuevo nombre ({u['nombre']}): ")
                        nuevo_correo = input(f"Nuevo correo ({u['correo']}): ")
                        nueva_edad = input(f"Nueva edad ({u['edad']}): ")
                        
                        # Actualizar los datos del diccionario solo si el usuario ingresó algo
                        if nuevo_nombre.strip() != "": u['nombre'] = nuevo_nombre
                        if nuevo_correo.strip() != "": u['correo'] = nuevo_correo
                        if nueva_edad.strip() != "": u['edad'] = nueva_edad
                        
                        print("Usuario actualizado exitosamente.")
                        encontrado = True
                        break
                        
                if not encontrado:
                    print("Error: El usuario a actualizar no existe.")
                    
        elif opcion == '5':
            # e) Eliminar usuario
            print("\n-- Eliminar Usuario --")
            if len(usuarios) == 0:
                 print("Aviso: La lista de usuarios está vacía.")
            else:
                id_eliminar = input("Ingrese el ID del usuario a eliminar: ")
                encontrado = False
                
                for u in usuarios:
                    if u['id'] == id_eliminar:
                        usuarios.remove(u)
                        print("Usuario eliminado exitosamente.")
                        encontrado = True
                        break
                        
                if not encontrado:
                    print("Error: El usuario a eliminar no existe.")
                    
        elif opcion == '6':
            # f) Salir del programa
            print("\nSaliendo del sistema. ¡Hasta luego!")
            break
            
        else:
            # Validación de opción incorrecta
            print("Opción no válida. Por favor, seleccione un número del 1 al 6.")

# Punto de entrada de ejecución del programa
if __name__ == "__main__":
    principal()