# Fase 5 - Evaluación Final POA
# Problema 3: Gestión de inventario
# Curso: Fundamentos de Programación
# Estudiante: Juan Pablo Varela

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Calcula cuántas unidades deben solicitarse para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reabastecimiento(inventario):
    """Muestra la cantidad que debe solicitarse para cada artículo."""
    print("\nREPORTE DE REABASTECIMIENTO")
    print("-" * 55)
    print(f"{'Código':<10}{'Artículo':<22}{'Cantidad a pedir':>18}")
    print("-" * 55)

    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{codigo:<10}{nombre:<22}{cantidad:>18}")


def main():
    # Matriz: [código, nombre, stock actual, stock mínimo requerido]
    inventario = [
        [101, "Cuaderno", 12, 20],
        [102, "Lapicero", 35, 25],
        [103, "Borrador", 4, 15],
        [104, "Regla", 10, 10],
        [105, "Carpeta", 6, 18]
    ]

    mostrar_reabastecimiento(inventario)


if __name__ == "__main__":
    main()
