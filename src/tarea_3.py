# =============================================================================================
# Nombre: MIGUEL AUGUSTO ISMERIO LEGARRETA
# Institución: CBTis 70
# Tarea: 3
# =============================================================================================

# ==========================================
# Parte 1. Conversor de temperatura
# ==========================================
print("---------- PARTE 1: Conversor de Temperatura ----------")
celsius = float(input("Ingresa la temperatura en grados Celsius: "))

print("Selecciona el tipo de conversión:")
print("1. Celsius a Fahrenheit")
print("2. Celsius a Kelvin")
opcion_temp = input("Elige una opción (1 o 2): ")

if opcion_temp == '1':
    fahrenheit = (celsius * 9/5) + 32
    print(f"Resultado: {celsius}°C equivalen a {fahrenheit:.2f}°F\n")
elif opcion_temp == '2':
    kelvin = celsius + 273.15
    print(f"Resultado: {celsius}°C equivalen a {kelvin:.2f}K\n")
else:
    print("Opción no válida. Conversión omitida.\n")


# ==========================================
# Parte 2. Validador de rango
# ==========================================
print("---------- PARTE 2: Validador de Rango ----------")
calificacion = float(input("Ingresa una calificación (0 a 100): "))

if 0 <= calificacion <= 100:
    print("Valor válido. La calificación está dentro del rango permitido.\n")
else:
    print("Valor NO válido. La calificación está fuera del rango de 0 a 100.\n")


# ==========================================
# Parte 3. Sumatoria con valor centinela
# ==========================================
print("---------- PARTE 3: Sumatoria con Valor Centinela ----------")
print("Ingresa números para sumarlos. Ingresa '0' para finalizar e imprimir el total.")
suma_total = 0.0

while True:
    numero = float(input("Ingresa un número: "))
    
    if numero == 0:
        break
        
    suma_total = suma_total + numero

print(f"La suma total de los números ingresados es: {suma_total}\n")


# ==========================================
# Parte 4. Programa de intentos de PIN
# ==========================================
print("---------- PARTE 4: Sistema de Acceso con PIN ----------")
PIN_CORRECTO = "2468"
intentos_maximos = 3
intentos_actuales = 0

while intentos_actuales < intentos_maximos:
    pin_ingresado = input("Ingresa tu PIN de 4 dígitos: ")
    
    if pin_ingresado == PIN_CORRECTO:
        print("¡Acceso permitido! Bienvenido al sistema.")
        break 
    else:
        intentos_actuales += 1
        intentos_restantes = intentos_maximos - intentos_actuales
        
        if intentos_restantes > 0:
            print(f"PIN incorrecto. Te quedan {intentos_restantes} intento(s).")

if intentos_actuales == intentos_maximos:
    print("Acceso bloqueado. Has agotado el número máximo de intentos permitidos.")