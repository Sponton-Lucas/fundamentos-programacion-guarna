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

