def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
    return cantidad_pedir

inventario = [
    ['A001', 'Gaseosa Coca Cola', 4, 15],
    ['A002', 'Agua Saborizada', 10, 10],
    ['A003', 'Gatorade', 18, 12],
    ['A004', 'Papa Margarita Clásica', 0, 20],
    ['A005', 'Bocadillo de Guayaba', 7, 25]
]

for fila in inventario:
    codigo = fila[0]
    nombre = fila[1]
    stock_actual = fila[2]
    stock_minimo = fila[3]
    cantidad_a_solicitar = calcular_cantidad_pedir(stock_actual, stock_minimo)
    print('Artículo:', nombre, '|', 'Cantidad a Solicitar:', cantidad_a_solicitar)
