# ==============================================================================
# UNAD - Fundamentos de Programación
# Fase 5 - Evaluación Final POA
#
# Nombre del estudiante: Julián Andrés Del Campo Quevedo
# Grupo: 213022_562
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia
# ==============================================================================

"""
PROBLEMA 3: Control de Inventario y Reabastecimiento

Descripción:
Herramienta que procesa una matriz de inventario y determina automáticamente
la cantidad exacta de unidades que deben ser reabastecidas por cada artículo.

Estructura de la matriz por fila:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
"""

# Constantes para los índices de las columnas de la matriz
INDICE_CODIGO = 0
INDICE_NOMBRE = 1
INDICE_STOCK_ACTUAL = 2
INDICE_STOCK_MINIMO = 3


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta de unidades a solicitar para un artículo.

    Regla de negocio:
    - Si Stock actual < Stock mínimo: retorna (Stock mínimo - Stock actual).
    - Si Stock actual >= Stock mínimo: retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def procesar_inventario(matriz_inventario: list) -> list:
    """
    Recorre la matriz de inventario e invoca la función de cálculo
    para obtener las solicitudes de reabastecimiento.
    """
    reporte_reabastecimiento = []

    for articulo in matriz_inventario:
        nombre = articulo[INDICE_NOMBRE]
        stock_actual = int(articulo[INDICE_STOCK_ACTUAL])
        stock_minimo = int(articulo[INDICE_STOCK_MINIMO])

        # Invocación de la función modular
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        # Guardar resultado (Nombre del artículo, Cantidad exacta a pedir)
        reporte_reabastecimiento.append((nombre, cantidad_pedir))

    return reporte_reabastecimiento


def mostrar_reporte(reporte_reabastecimiento: list) -> None:
    """
    Imprime en pantalla la lista con los nombres de los artículos
    y las cantidades exactas a solicitar.
    """
    print("\n" + "=" * 65)
    print("         SISTEMA DE CONTROL DE INVENTARIO Y REABASTECIMIENTO")
    print("=" * 65)
    print(f"{'NOMBRE DEL ARTÍCULO':<40} | {'CANTIDAD A PEDIR':<20}")
    print("-" * 65)

    articulos_pedidos = 0
    total_unidades = 0

    for nombre, cantidad in reporte_reabastecimiento:
        print(f"{nombre:<40} | {cantidad:<20}")
        if cantidad > 0:
            articulos_pedidos += 1
            total_unidades += cantidad

    print("-" * 65)
    print(f"Total de artículos que requieren reabastecimiento: {articulos_pedidos}")
    print(f"Total de unidades a solicitar al proveedor: {total_unidades}")
    print("=" * 65 + "\n")


def main():
    """
    Función principal que inicializa la matriz y coordina el flujo.
    """
    # Matriz con 6 artículos (supera el mínimo de 5 requerido)
    inventario = [
        ["ART-001", "Teclado Mecánico RGB", 12, 15],        # Requiere 3
        ["ART-002", "Mouse Inalámbrico Ergonómico", 25, 20], # Requiere 0
        ["ART-003", "Monitor 24 Pulgadas FHD", 4, 10],       # Requiere 6
        ["ART-004", "Auriculares Gamer USB", 8, 8],         # Requiere 0
        ["ART-005", "Disco Duro Externo 1TB", 3, 12],       # Requiere 9
        ["ART-006", "Silla Ergonómica de Oficina", 18, 10]   # Requiere 0
    ]

    # Procesar datos de la matriz
    resultados = procesar_inventario(inventario)

    # Mostrar la salida requerida
    mostrar_reporte(resultados)


if __name__ == "__main__":
    main()