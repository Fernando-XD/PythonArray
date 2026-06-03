matriz = []

for fila in range(3):
    fila_actual = []

    for columna in range(3):
        valor = int(input(f"Ingrese valor [{fila}][{columna}]: "))
        fila_actual.append(valor)

    matriz.append(fila_actual)

print("\nMatriz almacenada:")

for fila in matriz:
    print(fila)