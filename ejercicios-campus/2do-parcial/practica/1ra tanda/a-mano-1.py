

def leer(archivo):
    linea = archivo.readline()
    if linea:
        dia, codigo_pasaje, cant_vendida, monto = linea.strip().split(",")
        dia = int(dia)
        codigo_pasaje = int(codigo_pasaje)
        cant_vendida = int(cant_vendida)
        monto = float(monto)
    else:
        dia = codigo_pasaje = cant_vendida = monto = None
    return dia, codigo_pasaje, cant_vendida, monto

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

def procesar_terminal(archivo, dia_actual, cod_pasaje, cant_vendida, monto, dia_minimo):
    total_pasajes = 0
    total_recaudado = 0
    
    while dia_actual is not None and dia_actual == dia_minimo:
        total_pasajes += cant_vendida
        total_recaudado += monto
        
        dia_actual, cod_pasaje, cant_vendida, monto = leer(archivo)
    return total_pasajes, total_recaudado, dia_actual, cod_pasaje, cant_vendida, monto

def procesar_archivos(t1, t2, t3, t4, salida):
    dia1, cod_p1, cant_v1, monto1 = leer(t1)
    dia2, cod_p2, cant_v2, monto2 = leer(t2)
    dia3, cod_p3, cant_v3, monto3 = leer(t3)
    dia4, cod_p4, cant_v4, monto4 = leer(t4)
    
    while dia1 is not None or dia2 is not None or dia3 is not None or dia4 is not None:
        dia_minimo = calcular_minimo(dia1, dia2, dia3, dia4)
        
        tot_pasajes1, tot_recaudado1, dia1, cod_p1, cant_v1, monto1 = procesar_terminal(t1, dia1, cod_p1, cant_v1, monto1, dia_minimo)
        tot_pasajes2, tot_recaudado2, dia2, cod_p2, cant_v2, monto2 = procesar_terminal(t2, dia2, cod_p2, cant_v2, monto2, dia_minimo)
        tot_pasajes3, tot_recaudado3, dia3, cod_p3, cant_v3, monto3 = procesar_terminal(t3, dia3, cod_p3, cant_v3, monto3, dia_minimo)
        tot_pasajes4, tot_recaudado4, dia4, cod_p4, cant_v4, monto4 = procesar_terminal(t4, dia4, cod_p4, cant_v4, monto4, dia_minimo)
        
        total_pasajes_sucursales = tot_pasajes1 + tot_pasajes2 + tot_pasajes3 + tot_pasajes4
        total_recaudado_sucursales = tot_recaudado1 + tot_recaudado2 + tot_recaudado3 + tot_recaudado4
        promedio_x_pasaje = total_recaudado_sucursales / total_pasajes_sucursales
        
        mayor_venta = tot_pasajes1
        terminal_mayor = "01"
        
        if tot_pasajes2 > mayor_venta:
            mayor_venta = tot_pasajes2
            terminal_mayor = "02"
        elif tot_pasajes2 == mayor_venta:
            terminal_mayor = terminal_mayor + "02"
        
        if tot_pasajes3 > mayor_venta:
            mayor_venta = tot_pasajes3
            terminal_mayor = "03"
        elif tot_pasajes3 == mayor_venta:
            terminal_mayor = terminal_mayor + "03"
        
        if tot_pasajes4 > mayor_venta:
            mayor_venta = tot_pasajes4
            terminal_mayor = "04"
        elif tot_pasajes4 == mayor_venta:
            terminal_mayor = terminal_mayor + "04"
        
        salida.write(f"{dia_minimo},{total_pasajes_sucursales},{total_recaudado_sucursales},{promedio_x_pasaje},{terminal_mayor}\n")

def main():
    t1 = open("terminal01.csv")
    t2 = open("terminal02.csv")
    t3 = open("terminal03.csv")
    t4 = open("terminal04.csv")
    salida = open("resumen_pasajes.csv", "w")
    procesar_archivos(t1, t2, t3, t4, salida)
    t1.close()
    t2.close()
    t3.close()
    t4.close()
    salida.close()

main()