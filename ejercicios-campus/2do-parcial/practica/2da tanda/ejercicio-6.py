# 1) Una cadena de supermercados posee 4 sucursales.
# archivos: ventas01.csv, ventas02.csv, ventas03.csv, ventas04.csv.
# Cada registro tiene: dia, codigo_producto, cantidad_vendida.
# Los archivos estan ordenados por dia. * y producto falto aclarar.
# Se solicita generar productos_dia.csv donde para cada dia informar:
# dia, cantidad_total_vendida, codigo_producto_mas_vendido, cantidad_del_producto_mas_vendido.
# Importante: El producto mas vendido debe calcularse sumando las ventas de las 4 sucursales 
# para ese dia.
# Restricciones: procesamiento simultaneo, sin listas, sin diccionarios, sin cargar archivos completos.

VALOR_ALTO = 99999999


def leer(archivo):
    linea = archivo.readline()

    if linea:
        dia, cod_producto, cant_vendida = linea.strip().split(",")

        dia = int(dia)
        cod_producto = int(cod_producto)
        cant_vendida = int(cant_vendida)

    else:
        dia = VALOR_ALTO
        cod_producto = VALOR_ALTO
        cant_vendida = 0

    return dia, cod_producto, cant_vendida


def procesar_producto(archivo,
                      dia_actual,
                      cod_actual,
                      cant_actual,
                      dia_objetivo,
                      cod_objetivo):

    total_producto = 0

    while (dia_actual == dia_objetivo and
           cod_actual == cod_objetivo):

        total_producto += cant_actual

        dia_actual, cod_actual, cant_actual = leer(archivo)

    return total_producto, dia_actual, cod_actual, cant_actual


def procesar_archivos(v1, v2, v3, v4, salida):

    dia1, cod1, cant1 = leer(v1)
    dia2, cod2, cant2 = leer(v2)
    dia3, cod3, cant3 = leer(v3)
    dia4, cod4, cant4 = leer(v4)

    while (dia1 != VALOR_ALTO or
           dia2 != VALOR_ALTO or
           dia3 != VALOR_ALTO or
           dia4 != VALOR_ALTO):

        dia_min = min(dia1, dia2, dia3, dia4)

        total_dia = 0

        mayor_producto = 0
        codigo_mayor = 0

        while (dia1 == dia_min or
               dia2 == dia_min or
               dia3 == dia_min or
               dia4 == dia_min):

            cod_min = VALOR_ALTO

            if dia1 == dia_min and cod1 < cod_min:
                cod_min = cod1

            if dia2 == dia_min and cod2 < cod_min:
                cod_min = cod2

            if dia3 == dia_min and cod3 < cod_min:
                cod_min = cod3

            if dia4 == dia_min and cod4 < cod_min:
                cod_min = cod4

            total_producto = 0

            if dia1 == dia_min and cod1 == cod_min:
                cant_prod, dia1, cod1, cant1 = procesar_producto(
                    v1, dia1, cod1, cant1,
                    dia_min, cod_min)

                total_producto += cant_prod

            if dia2 == dia_min and cod2 == cod_min:
                cant_prod, dia2, cod2, cant2 = procesar_producto(
                    v2, dia2, cod2, cant2,
                    dia_min, cod_min)

                total_producto += cant_prod

            if dia3 == dia_min and cod3 == cod_min:
                cant_prod, dia3, cod3, cant3 = procesar_producto(
                    v3, dia3, cod3, cant3,
                    dia_min, cod_min)

                total_producto += cant_prod

            if dia4 == dia_min and cod4 == cod_min:
                cant_prod, dia4, cod4, cant4 = procesar_producto(
                    v4, dia4, cod4, cant4,
                    dia_min, cod_min)

                total_producto += cant_prod

            total_dia += total_producto

            if total_producto > mayor_producto:
                mayor_producto = total_producto
                codigo_mayor = cod_min

        salida.write(
            f"{dia_min},{total_dia},{codigo_mayor},{mayor_producto}\n"
        )


def main():

    v1 = open("ventas01.csv")
    v2 = open("ventas02.csv")
    v3 = open("ventas03.csv")
    v4 = open("ventas04.csv")

    salida = open("productos_dia.csv", "w")

    procesar_archivos(v1, v2, v3, v4, salida)

    v1.close()
    v2.close()
    v3.close()
    v4.close()

    salida.close()


main()