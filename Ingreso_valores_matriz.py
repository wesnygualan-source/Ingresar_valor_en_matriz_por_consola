# En el siguiente código se van a ingresar los valores de una matriz de 5x5 por consola
print("Ingrese los valores para crear una matriz de 5x5:")
print("-" * 50) 

#Ingresar valores enteros
matriz = [] # Se crea una lista vacía para almacenar los valores de la matriz ")
for i in range(5): # i representa las filas
    fila = [] # Se crea una lista vacía para almacenar los valores de cada fila
    for j in range(5): # j representa las columnas
        valor = int(input(f"Ingrese el valor de la posición [{i}][{j}]: ")) 
        fila.append(valor) # Se agrega el valor ingresado a la lista de la fila
    matriz.append(fila) # Se agrega la fila completa a la matriz

# Mostrar la matriz
print("Matriz ingresada: ")
