# =============================================================================================
# Nombre: MIGUEL AUGUSTO ISMERIO LEGARRETA
# Institución: CBTis 70
# Tarea: 2
# =============================================================================================

# 1. Concatenacion estandar (+)
nombre_1 = 'Ana'
apellido_1 = 'Perez'

nombre_completo_1 = nombre_1 + ' ' + apellido_1
print('Concatenacion estandar (+):',nombre_completo_1)

# 2. Concatenacion con f-strings
nombre_2 = 'Juan'
apellido_2 = 'Gomez'    
nombre_completo_2 = f'{nombre_2} {apellido_2}'
print('Concatenacion con f-strings:', nombre_completo_2)

# 3. Concatenacion con ,join()
nombre_3 = 'Maria'
apellido_3 = 'Lopez'
nombre_completo_3 = ' '.join([nombre_3, apellido_3])
print('Concatenacion con join():', nombre_completo_3)
