# C) La ferretería Fede Reía quedó tan contenta con el trabajo anterior que les encargó una nueva
# aplicación. En el archivo stock.csv tiene los códigos de cada artículo con su correspondiente stock
# del mes anterior. Este archivo está ordenado por código de artículo. Ejemplo:
# 123,45
# 160,52
# Además, hay otro archivo novedades.csv que tiene los códigos de cada artículo junto a la
# cantidad comprada y la cantidad vendida en el mes (en ese orden). Este archivo también está
# ordenado por código de artículo. Ejemplo:
# 110,50,20 --> del artículo 110 se compraron 50 unidades y se vendieron
# 320
# 123,20,15
# Te piden realizar un programa en Python, compuesto por funciones y que respete las prácticas
# y conceptos vistos en clase; y que cumpla con los siguientes requerimientos:
# Recorriendo una sola vez ambos archivos y sin cargarlos en estructuras adicionales, como listas
# o diccionarios, actualices el archivo de stock, teniendo en cuenta que, si llegara a quedar un
# artículo con stock negativo, hay que colocar esa línea en un archivo errores.csv.

def leer_stock(archivo):
    linea = archivo.readline()
    if linea:
        codigo, stock = linea.strip().split(",")
        codigo = int(codigo)
        stock = int(stock)
    else:
        codigo = stock = None
    return codigo, stock

def leer_novedades(novedades):
    linea = novedades.readline()
    if linea:
        codigo, compradas, vendidas = linea.strip().split(",")
        codigo = int(codigo)
        compradas = int(compradas)
        vendidas = int(vendidas)
    else:
        codigo = compradas = vendidas = None

def actualizar(stock_maestro, novedades, stock_actualizado, errores):
    cod_s, stock = leer_stock(stock_maestro)
    cod_n, compradas, vendidas = leer_novedades(novedades)
    while cod_s != None and cod_n != None:
        if cod_s == cod_n:
            stock_nuevo = stock + compradas - vendidas
            stock_actualizado.write(f"{cod_s},{stock_nuevo}\n")
            if stock_nuevo < 0:
                errores.write(f"{cod_s},{stock_nuevo}\n")
            cod_s, stock = leer_stock(stock_maestro)
            cod_n, compradas, vendidas = leer_novedades(novedades)
        elif cod_s < cod_n:
            stock_actualizado.write(f"{cod_s},{stock}\n")
            cod_s, stock = leer_stock(stock_maestro)
        else:
            cod_n, compradas, vendidas = leer_novedades(novedades)
    while cod_s != None:
        stock_actualizado.write(f"{cod_s},{stock}\n")
        cod_s, stock = leer_stock(stock_maestro)

def main():
    stock = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/ejercicio-3-campus-stock.csv")
    novedades = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/ejercicio-3-campus-novedades.csv")
    stock_actualizado = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/ejercicio-3-campus-stock_actualizado.csv", "w")
    errores = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/ejercicio-3-campus-errores.csv", "w")
    
    actualizar(stock, novedades, stock_actualizado, errores)
    
    stock.close()
    novedades.close()
    stock_actualizado.close()
    errores.close()

main()