# Problema 3: Control de inventario y reabastecimiento

# Matriz: [codigo, nombre, stock_actual, stock_minimo]
inventario = [
    [101, "Teclado", 8, 15],
    [102, "Mouse", 20, 10],
    [103, "Monitor", 3, 8],
    [104, "Audifonos", 5, 12],
    [105, "Memoria USB", 18, 15]
]

# Funcion que calcula cuantas unidades se deben solicitar
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Recorrer la matriz y mostrar los resultados
print("REPORTE DE REABASTECIMIENTO")
print("----------------------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_cantidad_pedir(
        stock_actual, stock_minimo
    )

    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Cantidad a solicitar:", cantidad_pedir)
    print("----------------------------------------")
