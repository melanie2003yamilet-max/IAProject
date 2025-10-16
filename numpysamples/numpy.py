import numpy.py as np

# Crear un arreglo 7x7 con números aleatorios del 0 al 100
arreglo = np.random.randint(0, 101, size=(7, 7))  # 101 es exclusivo

print("Arreglo original 7x7:")
print(arreglo)

# Aplicar filtro: solo valores entre 40 y 60 (inclusive)
filtro = (arreglo >= 40) & (arreglo <= 60)
arreglo_filtrado = arreglo[filtro]

print("\nValores entre 40 y 60:")
print(arreglo_filtrado)
