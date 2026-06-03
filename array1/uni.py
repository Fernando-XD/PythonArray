numeros = []

for i in range(5):
    numero = int(input(f"Ingrese el número {i + 1}: "))
    numeros.append(numero)

print("\nArray almacenado:")
print(numeros)

print("\nElementos del array:")
for numero in numeros:
    print(numero)