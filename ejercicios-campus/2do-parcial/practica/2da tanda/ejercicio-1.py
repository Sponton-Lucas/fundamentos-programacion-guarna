# 1) Una empresa de logistica tiene 3 sucursales. Cada sucursal genera un archivo con los envios realizados
# registroEnvio = 
# fecha -> AAAAMMDD  anio/mes/dia
# codigoPaquete -> entero
# peso -> real
# costo -> real
# los 3 archivos estan ordenados por fecha y codigo de paquete
# Se pide generar un unico archivo consolidado ordenado por FECHA, que contenga:
# registroDia =
# fecha, cantidadEnvios, pesoTotal, facturacionTotal
# es decir para cada fecha informar cantidad total de envios, el peso total transportado y la facturacion total, considerando
# las 3 sucursales.

def leer(archivo):
    linea = archivo.readline()
    if linea:
        fecha, cod_paquete, peso, costo = linea.strip().split(",")
        fecha = int(fecha)
        cod_paquete = int(cod_paquete)
        peso = float(peso)
        costo = float(costo)
    else:
        fecha = cod_paquete = peso = costo = None
    return fecha, cod_paquete, peso, costo

def calcular_minimo(fecha1, fecha2, fecha3):
    minimo = None
    
    if fecha1 is not None and (minimo is None or fecha1 < minimo):
        minimo = fecha1
    if fecha2 is not None and (minimo is None or fecha2 < minimo):
        minimo = fecha2
    if fecha3 is not None and (minimo is None or fecha3 < minimo):
        minimo = fecha3
    return minimo

def procesar_sucursal(archivo, fecha_actual, cod_paquete, peso, costo, fecha_objetivo):
    cant_envios = 0
    peso_tot = 0
    fact_tot = 0
    
    while fecha_actual is not None and fecha_actual == fecha_objetivo:
        cant_envios += 1
        peso_tot += peso
        fact_tot += costo
        
        fecha_actual, cod_paquete, peso, costo = leer(archivo)
    return cant_envios, peso_tot, fact_tot, fecha_actual, cod_paquete, peso, costo

def procesar_archivos(s1, s2, s3, salida):
    fecha1, cod_paquete1, peso1, costo1 = leer(s1)
    fecha2, cod_paquete2, peso2, costo2 = leer(s2)
    fecha3, cod_paquete3, peso3, costo3 = leer(s3)
    
    while fecha1 is not None or fecha2 is not None or fecha3 is not None:
        fecha_minima = calcular_minimo(fecha1, fecha2, fecha3)
        
        cant_envios1, peso_tot1, fact_tot1, fecha1, cod_paquete1, peso1, costo1 = procesar_sucursal(s1, fecha1, cod_paquete1, peso1, costo1, fecha_minima)
        cant_envios2, peso_tot2, fact_tot2, fecha2, cod_paquete2, peso2, costo2 = procesar_sucursal(s2, fecha2, cod_paquete2, peso2, costo2, fecha_minima)
        cant_envios3, peso_tot3, fact_tot3, fecha3, cod_paquete3, peso3, costo3 = procesar_sucursal(s3, fecha3, cod_paquete3, peso3, costo3, fecha_minima)
        
        total_cantidad_envios = cant_envios1 + cant_envios2 + cant_envios3
        total_peso_transportado = peso_tot1 + peso_tot2 + peso_tot3
        total_facturado = fact_tot1 + fact_tot2 + fact_tot3
        
        salida.write(f"{fecha_minima},{total_cantidad_envios},{total_peso_transportado},{total_facturado}\n")

def main():
    s1 = open("sucursal01.csv")
    s2 = open("sucursal02.csv")
    s3 = open("sucursal03.csv")
    salida = open("salida.csv", "w")
    procesar_archivos(s1, s2, s3, salida)
    s1.close()
    s2.close()
    s3.close()
    salida.close()

main()  