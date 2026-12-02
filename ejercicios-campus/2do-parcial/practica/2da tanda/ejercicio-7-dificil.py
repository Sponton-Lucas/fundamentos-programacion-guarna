# 1) Una empresa de logistica posee 5 centros de distribucion.
# Dispone de los archivos:
# centro01.csv, centro02.csv, centro03.csv, centro04.csv, centro05.csv
# Cada registro contiene:
# fecha, codigo_producto, cantidad_enviada, importe_facturado, kilometros_recorridos.
# ej: 20261101,100,5,25000,120
#     20261101,200,3,18000, 80
#     20261102,100,4,20000,95
# Los archivos se encuentran ordenados por fecha, y una misma fecha puede repetirse multiples veces.
# Se solicita generar un archivo resumen_logistica.csv que contenga para cada fecha:
# fecha, total_productos_enviados, total_facturado, promedio_facturado_por_envio, 
# total_kilometros_recorridos, codigo_producto_mas_enviado, cantidad_enviada_del_producto_mas_enviado,
# centro_con_mayor_facturacion.
# Consideraciones: para obtener codigo_producto_mas_enviado, deberan sumarse todas las cantidades
# enviadas de dicho producto entre los 5 centros para esa fecha
# En caso de empate informar el menor codigo de producto.
# Para el centro con mayor facturacion, si varios centros empatan: informar todos los codigos
# concatenados. por ej: "0104".
# Restricciones: No utilizar listas, no utilizar diccionarios, no cargar archivos completos en
# memoria, procesar simultaneamente los 5 archivos.
