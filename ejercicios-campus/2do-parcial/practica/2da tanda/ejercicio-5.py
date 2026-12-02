# 1) Una empresa de transporte posee 3 sucursales. Dispone de los archivos:
# pasajes01.csv, pasajes02.csv, pasajes03.csv.
# Cada registro contiene: dia, cantidad_pasajes, recaudacion.
# Los archivos estan ordenados por dia.
# Se solicita generar un archivo: resumen.csv que contenga para cada dia:
# dia, total_pasajes_vendidos, total_recaudado considerando las 3 sucursales.
# Restricciones:
# Procesar simultaneamente los archivos, no cargar archivos completos en memoria, no usar 
# listas ni diccionarios.

def leer(archivo):
    linea = archivo.readline()
    if linea:
        dia, cant_pasaj, recaudacion = linea.strip().split(",")
        dia = int(dia)
        cant_pasaj = int(cant_pasaj)
        recaudacion = float(recaudacion)
    else:
        #dia = cant_pasaj = recaudacion = None
        dia = 999999
        cant_pasaj = 0
        recaudacion = 0
    return dia, cant_pasaj, recaudacion

def procesar_sucursal(archivo, dia_actual, cant_pasaj, recaudacion_actual, dia_objetivo):
    total_pasajes_vendidos = 0
    total_recaudado = 0
    
    while dia_actual != 999999 and dia_actual == dia_objetivo:
        total_pasajes_vendidos += cant_pasaj
        total_recaudado += recaudacion_actual
        
        dia_actual, cant_pasaj, recaudacion_actual = leer(archivo)
    return total_pasajes_vendidos, total_recaudado, dia_actual, cant_pasaj, recaudacion_actual

def procesar_archivos(p1, p2, p3, salida):
    dia1, cant_pasaj1, recaudacion1 = leer(p1)
    dia2, cant_pasaj2, recaudacion2 = leer(p2)
    dia3, cant_pasaj3, recaudacion3 = leer(p3)
    
    while dia1 != 999999 or dia2 != 999999 or dia3 != 999999:
        dia_minimo = min(dia1, dia2, dia3)
        
        total_pasajes_vendidos1, total_recaudado1, dia1, cant_pasaj1, recaudacion1 = procesar_sucursal(p1, dia1, cant_pasaj1, recaudacion1, dia_minimo)
        total_pasajes_vendidos2, total_recaudado2, dia2, cant_pasaj2, recaudacion2 = procesar_sucursal(p2, dia2, cant_pasaj2, recaudacion2, dia_minimo)
        total_pasajes_vendidos3, total_recaudado3, dia3, cant_pasaj3, recaudacion3 = procesar_sucursal(p3, dia3, cant_pasaj3, recaudacion3, dia_minimo)
        
        total_vendidos_sucursales = total_pasajes_vendidos1 + total_pasajes_vendidos2 + total_pasajes_vendidos3
        total_recaudado_sucursales = total_recaudado1 + total_recaudado2 + total_recaudado3
        
        salida.write(f"{dia_minimo},{total_vendidos_sucursales},{total_recaudado_sucursales}\n")

def main():
    p1 = open("pasajes01.csv")
    p2 = open("pasajes02.csv")
    p3 = open("pasajes03.csv")
    salida = open("resumen.csv", "w")
    procesar_archivos(p1, p2, p3, salida)
    p1.close()
    p2.close()
    p3.close()
    salida.close()
main()