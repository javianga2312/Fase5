articulos = [
    [1001, "Esferos", 120, 120],
    [1002, "Cuadernos", 80, 80],
    [1003, "Borradores", 120, 200],
    [1004, "Reglas", 40, 80],
    [1005, "Marcadores", 300, 200],
    [1006, "Carpetas", 260, 150]
]

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

def mostrar_reporte(lista_articulos):
    print("\n=== REPORTE INVENTARIO PAPELERÍA PANGARITAS ===\n")
    
    for articulo in lista_articulos:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad_a_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)   
        print(
            f"Código: {codigo} | "
            f"Artículo: {nombre:<10} | "
            f"Stock actual: {stock_actual:<3} | "
            f"Stock mínimo: {stock_minimo:<3} | "
            f"Cantidad a pedir: {cantidad_a_pedir}"
        )
        
if __name__ == "__main__":
    mostrar_reporte(articulos)
    print("\n=== FIN DEL REPORTE ===\n")
