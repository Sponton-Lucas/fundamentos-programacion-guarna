# Escribir un programa modular en python( compuesto por funciones) que procese los archivos de las ventas diarias de las
# 4 sucursales de una cadena de articulos de limpieza.
# Los archivos estan identificados por: ventas01.csv, ventas02.csv, ventas03.csv y ventas04.csv.
# El contenido de los archivos es: dia, codigo_articulo, cantidad_vendida, total_facturado.
# Los archivos estan ordenados por dia y el mismo puede repetirse, ya que cada venta esta reflejada por separado.
# Se solicita generar un unico archivo de ventas_mensuales.csv que contenga para cada dia del mes:
# el dia, el total vendido de las 4 sucursales, el total facturado de las 4 sucursales, el mayor total facturado por sucursal
# y el codigo de la sucursal que mas facturo("01", "02", "03", "04"). En caso que mas de una sucursal haya facturado el maximo
# dejar por ejemplo "0103"(indica que ese dia las sucursales 01 y 03 facturaron lo mismo).
# Los archivos no pueden ser cargados en su totalidad en memoria y se deben procesar de forma simultanea. No pueden ser utilizadas
# estructuras de datos del tipo listas o diccionarios para almacenamiento masivo de datos.
MAX = 99999999

def leer(archivo):
    linea = archivo.readline()
    if linea:
        dia, cod_articulo, cant_vendida, total_facturado = linea.strip().split(",")
        dia = int(dia)
        cod_articulo = int(cod_articulo)
        cant_vendida = int(cant_vendida)
        total_facturado = float(total_facturado)
    else:
        dia = MAX
        cod_articulo = MAX
        cant_vendida = 0
        total_facturado = 0
    return dia, cod_articulo, cant_vendida, total_facturado

def procesar_sucursal(archivo, dia_actual, cod_art, cant_ven, facturado, dia_objetivo):
    tot_vendido = 0
    tot_fact = 0
    
    while dia_actual != MAX and dia_actual == dia_objetivo:
        tot_vendido += cant_ven
        tot_fact += facturado
        
        dia_actual, cod_art, cant_ven, facturado = leer(archivo)
    return tot_vendido, tot_fact, dia_actual, cod_art, cant_ven, facturado

def procesar_archivos(v1, v2, v3, v4, v_mensual):
    dia1, cod_articulo1, cant_ven1, factura1 = leer(v1)
    dia2, cod_articulo2, cant_ven2, factura2 = leer(v2)
    dia3, cod_articulo3, cant_ven3, factura3 = leer(v3)
    dia4, cod_articulo4, cant_ven4, factura4 = leer(v4)
    
    
    while dia1 != MAX or dia2 != MAX or dia3 != MAX or dia4 != MAX:
        dia_min = min(dia1, dia2, dia3, dia4)
        
        tot_vendido1, tot_fact1, dia1, cod_articulo1, cant_ven1, factura1 = procesar_sucursal(v1, dia1, cod_articulo1, cant_ven1, factura1, dia_min)
        tot_vendido2, tot_fact2, dia2, cod_articulo2, cant_ven2, factura2 = procesar_sucursal(v2, dia2, cod_articulo2, cant_ven2, factura2, dia_min)
        tot_vendido3, tot_fact3, dia3, cod_articulo3, cant_ven3, factura3 = procesar_sucursal(v3, dia3, cod_articulo3, cant_ven3, factura3, dia_min)
        tot_vendido4, tot_fact4, dia4, cod_articulo4, cant_ven4, factura4 = procesar_sucursal(v4, dia4, cod_articulo4, cant_ven4, factura4, dia_min)
        
        total_ventas_sucursales = tot_vendido1 + tot_vendido2 + tot_vendido3 + tot_vendido4
        total_fact_sucursales = tot_fact1 + tot_fact2 + tot_fact3 + tot_fact4
        mayor_facturado = tot_fact1
        cod_mayor_facturado = "01"
        
        if tot_fact2 > mayor_facturado:
            mayor_facturado = tot_fact2
            cod_mayor_facturado = "02"
        elif tot_fact2 == mayor_facturado:
            cod_mayor_facturado = cod_mayor_facturado + "02"
        if tot_fact3 > mayor_facturado:
            mayor_facturado = tot_fact3
            cod_mayor_facturado = "03"
        elif tot_fact3 == mayor_facturado:
            cod_mayor_facturado = cod_mayor_facturado + "03"
        if tot_fact4 > mayor_facturado:
            mayor_facturado = tot_fact4
            cod_mayor_facturado = "04"
        elif tot_fact4 == mayor_facturado:
            cod_mayor_facturado = cod_mayor_facturado + "04"
        
        v_mensual.write(f"{dia_min},{total_ventas_sucursales},{total_fact_sucursales},{mayor_facturado},{cod_mayor_facturado}\n")

def main():
    v1 = open("ventas01.csv")
    v2 = open("ventas02.csv")
    v3 = open("ventas03.csv")
    v4 = open("ventas04.csv")
    v_mensual = open("ventas_mensuales.csv", "w")
    procesar_archivos(v1, v2, v3, v4, v_mensual)
    v1.close()
    v2.close()
    v3.close()
    v4.close()
    v_mensual.close()
main()