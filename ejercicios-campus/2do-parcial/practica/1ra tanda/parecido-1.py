# Una empresa de delivery trabaja con 4 zonas de reparto y registra los pedidos realizados en los archivos:
# pedidos01.csv, pedidos02.csv, pedidos03.csv, pedidos04.csv
# Cada archivo corresponde a una zona distinta.
# Los registros tienen el siguiente formato:
# dia, id_pedido, cantidad_productos, importe
# ej:
# 1,1001,3,2500.50
# 1,1002,2,1800.00
# 2,1003,5,4200.75
# Los archivos se encuentran ordenados por dia. El mismo dia puede aparecer varias veces por que cada 
# pedido se registra individualmente.
# Se pide: Desarrollar un programa que procese simultaneamente los 4 archivos y genere un archivo:
# resumen_mensual.csv. Sin cargar los archivos completos en memoria y sin utilizar listas o diccionarios
# para almacenamiento masivo de datos.
# El archivo de salida debera contener un registro por cada dia con el siguiente formato:
# dia, total_pedidos, total_importe, promedio_importe, zonas_superiores.
# donde:
# dia = dia procesado.
# total_pedidos = cantidad total de pedidos realizados entre las 4 zonas en ese dia.
# total_importe = suma de los importes facturados entre las 4 zonas en ese dia.
# promedio_importe = IMporte promedio por pedido de ese dia( total_importe / total_pedidos)
# zonas_superiores = codigo de la o las zonas cuyo importe total diario fue superior al promedio de facturacion
# por zona de ese dia. el promedio de facturacion por zona se calcula como:
# (total facturado zona 1 + zona 2 + zona3 +zona4) / 4
# ej, si la facturacion diaria de las zonas fue:
# zona1 = 1000, zona2= 3000, zona3= 2500, zona4= 500
# El promedio es 1750, las zonas q superan dicho promedio son 0203
# Restricciones: deben procesarse simultaneamente los 4 archivos, no pueden cargarse archivos
# completos en memoria, no pueden usarse listas ni diccionarios para almacenar todos los registros.
# debe realizarse una unica pasaca por cada archivo.

def leer(archivo):
    linea = archivo.readline()
    if linea:
        dia, id_pedido, cant, importe = linea.strip().split(",")
        dia = int(dia)
        id_pedido = int(id_pedido)
        cant = int(cant)
        importe = float(importe)
    else:
        dia = id_pedido = cant = importe = None
    return dia, id_pedido, cant, importe

def calcular_minimo(dia1, dia2, dia3, dia4):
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

def procesar_zona(archivo, dia_actual, id_pedido, cantidad, importe, dia_minimo):
    total_pedidos = 0
    total_importe = 0
    while dia_actual is not None and dia_actual == dia_minimo:
        total_pedidos += 1
        total_importe += importe
        
        dia_actual, id_pedido, cantidad, importe = leer(archivo)
    return total_pedidos, total_importe, dia_actual, id_pedido, cantidad, importe

def procesar_archivos(p1, p2, p3, p4, resumen_mensual):
    dia1, id1, cant1, impor1 = leer(p1)
    dia2, id2, cant2, impor2 = leer(p2)
    dia3, id3, cant3, impor3 = leer(p3)
    dia4, id4, cant4, impor4 = leer(p4)
    
    while dia1 is not None or dia2 is not None or dia3 is not None or dia4 is not None:
        dia_minimo = calcular_minimo(dia1, dia2, dia3, dia4)
        
        tot_pedidos1, facturado1, dia1, id1, cant1, impor1 = procesar_zona(p1, dia1, id1, cant1, impor1, dia_minimo)
        tot_pedidos2, facturado2, dia2, id2, cant2, impor2 = procesar_zona(p2, dia2, id2, cant2, impor2, dia_minimo)
        tot_pedidos3, facturado3, dia3, id3, cant3, impor3 = procesar_zona(p3, dia3, id3, cant3, impor3, dia_minimo)
        tot_pedidos4, facturado4, dia4, id4, cant4, impor4 = procesar_zona(p4, dia4, id4, cant4, impor4, dia_minimo)
        
        total_pedidos = tot_pedidos1 + tot_pedidos2 + tot_pedidos3 + tot_pedidos4
        total_importe = facturado1 + facturado2 + facturado3 + facturado4
        promedio_importe = total_importe / total_pedidos
        promedio_facturacion = total_importe / 4
        zonas_superiores = ""
        if facturado1 > promedio_facturacion:
            zonas_superiores = zonas_superiores + "01"
        if facturado2 > promedio_facturacion:
            zonas_superiores = zonas_superiores + "02"
        if facturado3 > promedio_facturacion:
            zonas_superiores = zonas_superiores + "03"
        if facturado4 > promedio_facturacion:
            zonas_superiores = zonas_superiores + "04"
        
        resumen_mensual.write(f"{dia_minimo},{total_pedidos},{total_importe},{promedio_importe},{zonas_superiores}\n")

def main():
    p1 = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/parecido-1-pedidos01.csv")
    p2 = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/parecido-1-pedidos02.csv")
    p3 = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/parecido-1-pedidos03.csv")
    p4 = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/parecido-1-pedidos04.csv")
    resumen_mensual = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/parecido-1-resumen_mensual.csv", "w")
    procesar_archivos(p1, p2, p3, p4, resumen_mensual)
    
    p1.close()
    p2.close()
    p3.close()
    p4.close()
    resumen_mensual.close()

main()