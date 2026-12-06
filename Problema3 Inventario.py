# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 3: Reabastecimiento de inventario

Estudiante: Oscar Camilo Tovar Alvarez
Grupo: 2204
"""

COD = 0
NOM = 1
STOCK = 2
MINIMO = 3


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def mostrar_informe(inventario):
    articulos_a_pedir = 0
    unidades_totales = 0

    print("=" * 52)
    print("      INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 52)
    print(f"{'Artículo':<25}{'Cantidad a pedir':>20}")
    print("-" * 52)

    for articulo in inventario:
        cantidad = calcular_cantidad_a_pedir(articulo[STOCK], articulo[MINIMO])
        print(f"{articulo[NOM]:<25}{cantidad:>20}")

        if cantidad > 0:
            articulos_a_pedir += 1
            unidades_totales += cantidad

    print("-" * 52)
    print(f"Artículos que requieren reabastecimiento: {articulos_a_pedir}")
    print(f"Total de unidades a solicitar: {unidades_totales}")
    print("=" * 52)


def main():
    inventario = [
        ["A001", "Cuaderno", 25, 30],
        ["A002", "Lápiz", 120, 100],
        ["A003", "Borrador", 8, 15],
        ["A004", "Regla", 40, 40],
        ["A005", "Marcador", 12, 20],
        ["A006", "Resma de papel", 5, 10],
        ["A007", "Pegante", 60, 45],
    ]

    mostrar_informe(inventario)


main()
