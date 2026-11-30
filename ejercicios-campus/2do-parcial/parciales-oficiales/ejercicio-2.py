# Escribir un programa en python, que procese los archivos de la venta de las 4 sucursales de una cadena 
# de artículos de limpieza.
# los archivos están identificados por : ventas01.csv, ventas02.csv, ventas03.csv y ventas04.csv, 
# el contenido de los archivos es el siguiente 
# dia, codigo_articulo, cantidad_vendida, total_facturado.
# los archivos están ordenados por el dia y el mismo puede repetirse, ya que cada venta se refleja por separado.
# se solicita generar un único archivo ventas_mensuales.csv que contenga para cada día del mes: 
# el dia, el total vendido de las 4 sucursales,
# el total facturado, el total facturado de las 4 sucursales, el mayor total facturado por sucursal y el código de la sucursal
# que más facturó. 
# en caso de que más de una sucursal haya facturado el máximo, dejar por ejemplo '0103'(indica que ese dia 
# las sucursales 01 y la 03 facturaron 
# lo mismo).
# los archivos no pueden ser cargados en su totalidad en memoria y se debe procesar de manera simultánea, 
# no se puede utilizar estructuras de 
# datos de tipo listas o diccionarios para almacenamiento masivo de datos.

def leer(archivo):
    linea = archivo.readline()
    if linea:
        dia, codigo, cantidad, total = linea.strip().split(",")
        dia = int(dia)
        codigo = int(codigo)
        cantidad = int(cantidad)
        total = float(total)
    else:
        dia = codigo = cantidad = total = None
    return dia, codigo, cantidad, total

def calcular_min(dia1, dia2, dia3, dia4):
    minimo = None
    if dia1 is not None and (minimo is None or dia1 < minimo):
        minimo = dia1
    if dia2 is not None and (minimo is None or dia2 < minimo):
        minimo = dia2
    if dia3 is not None and (minimo is None or dia3 < minimo):
        minimo = dia3
    if dia4 is not None and (minimo is None or dia4 < minimo):
        minimo = dia4
    return minimo

def procesar_sucursal(archivo, dia_actual, cod, cantidad, facturado, dia_objetivo):
    total_ventas = 0
    total_facturacion = 0
    
    while dia_actual is not None and dia_actual == dia_objetivo:
        total_ventas += cantidad
        total_facturacion += facturado
        
        dia_actual, cod, cantidad, facturado = leer(archivo)
    return total_ventas, total_facturacion, dia_actual, cod, cantidad, facturado

def procesar_archivos(v1, v2, v3, v4, v_mensuales):
    dia1, cod1, cant1, tot1 = leer(v1)
    dia2, cod2, cant2, tot2 = leer(v2)
    dia3, cod3, cant3, tot3 = leer(v3)
    dia4, cod4, cant4, tot4 = leer(v4)
    
    while dia1 is not None or dia2 is not None or dia3 is not None or dia4 is not None:
        dia_min = calcular_min(dia1, dia2, dia3, dia4)

        total_ventas1, total_facturacion1, dia1, cod1, cant1, tot1 = procesar_sucursal(v1, dia1, cod1, cant1, tot1, dia_min)
        total_ventas2, total_facturacion2, dia2, cod2, cant2, tot2 = procesar_sucursal(v2, dia2, cod2, cant2, tot2, dia_min)
        total_ventas3, total_facturacion3, dia3, cod3, cant3, tot3 = procesar_sucursal(v3, dia3, cod3, cant3, tot3, dia_min)
        total_ventas4, total_facturacion4, dia4, cod4, cant4, tot4 = procesar_sucursal(v4, dia4, cod4, cant4, tot4, dia_min)
        
        total_vendido = total_ventas1 + total_ventas2 + total_ventas3 + total_ventas4
        total_facturado = total_facturacion1 + total_facturacion2 + total_facturacion3 + total_facturacion4
        
        mayor_facturado = total_facturacion1
        sucursal_mayor_facturacion = "01"
        if total_facturacion2 > mayor_facturado:
            mayor_facturado = total_facturacion2
            sucursal_mayor_facturacion = "02"
        elif total_facturacion2 == mayor_facturado:
            sucursal_mayor_facturacion = sucursal_mayor_facturacion + "02"
        if total_facturacion3 > mayor_facturado:
            mayor_facturado = total_facturacion3
            sucursal_mayor_facturacion = "03"
        elif total_facturacion3 == mayor_facturado:
            sucursal_mayor_facturacion = sucursal_mayor_facturacion + "03"
        if total_facturacion4 > mayor_facturado:
            mayor_facturado = total_facturacion4
            sucursal_mayor_facturacion = "04"
        elif total_facturacion4 == mayor_facturado:
            sucursal_mayor_facturacion = sucursal_mayor_facturacion + "04"
        
        v_mensuales.write(f"{dia_min},{total_vendido},{total_facturado},{mayor_facturado},{sucursal_mayor_facturacion}\n")

def main():
    v1 = open("ejercicios-campus/2do-parcial/parciales-oficiales/csv/ejercicio-2-ventas01.csv")
    v2 = open("ejercicios-campus/2do-parcial/parciales-oficiales/csv/ejercicio-2-ventas02.csv")
    v3 = open("ejercicios-campus/2do-parcial/parciales-oficiales/csv/ejercicio-2-ventas03.csv")
    v4 = open("ejercicios-campus/2do-parcial/parciales-oficiales/csv/ejercicio-2-ventas04.csv")
    v_mensuales = open("ejercicios-campus/2do-parcial/parciales-oficiales/csv/ejercicio-2-ventas_mensuales.csv", "w")
    procesar_archivos(v1, v2, v3, v4, v_mensuales)
    
    v1.close()
    v2.close()
    v3.close()
    v4.close()
    v_mensuales.close()

main()