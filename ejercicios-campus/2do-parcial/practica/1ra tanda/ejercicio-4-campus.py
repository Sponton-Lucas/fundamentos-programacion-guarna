# La ferretería Fede Reía te pide un encargo: en el archivo ventas.csv tiene registradas todas las
# ventas del mes, con el siguiente formato:
# dia,id_articulo,cantidad,precio_unitario
# Ejemplo:
# 1,45,20,1.32
# 1,130,1,10.05
# 1,45,12,1.32
# 2,160,50,0.80
# Este archivo se encuentra ordenado por día.
# Te piden realizar un programa en Python, compuesto por funciones y que respete las prácticas
# y conceptos vistos en clase; que cumpla con los siguientes requerimientos:
# 1) Recorriendo una sola vez el archivo de ventas, sin cargarlo por completo en estructuras
# adicionales, como listas o diccionarios, hagas un Corte de Control por día. La aplicación
# deberá imprimir un total diario y un total general cuando termine de recorrer el archivo.
# 2) Mientras recorrés el archivo del punto anterior, tenés que generar un diccionario con
# los identificadores de los artículos y el monto recaudado en el mes para cada uno.
# 3) En base al diccionario generado en el punto anterior, imprimir un informe indicando:
# código de artículo, monto recaudado, ordenado por este último campo de mayor a
# menor.

def leer(ventas):
    linea = ventas.readline()
    if linea:
        dia , id_articulo, cantidad, precio = linea.strip().split(",")
        dia = int(dia)
        id_articulo = int(id_articulo)
        cantidad = int(cantidad)
        precio = float(precio)
    else:
        dia = id_articulo = cantidad = precio = None
    return dia, id_articulo, cantidad, precio

def ordenar_imprimir_dicc(recaudado_x_articulo):
    dicc = sorted(recaudado_x_articulo.items(), key=lambda x: x[1], reverse=True)
    print("Codigo articulo\tMonto recaudado")
    for articulo, monto in dicc:
        print(f"{articulo}\t\t{monto}")

def procesar_archivo(ventas):
    dia, id_articulo, cantidad, precio = leer(ventas)
    recaudado_x_articulo = {}
    total_general = 0
    print("Dia\tTotal Diario")
    while dia != None:
        dia_actual = dia
        total_diario = 0
        while dia != None and dia == dia_actual:
            total_diario += cantidad * precio
            if id_articulo in recaudado_x_articulo:
                recaudado_x_articulo[id_articulo] += cantidad * precio
            else:
                recaudado_x_articulo[id_articulo] = cantidad * precio
            dia, id_articulo, cantidad, precio = leer(ventas)
        print(f"{dia_actual}\t{total_diario}")
        total_general += total_diario
    print(f"Total general: {total_general}")
    ordenar_imprimir_dicc(recaudado_x_articulo)

def main():
    ventas = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/ejercicio-4-campus-ventas.csv")
    procesar_archivo(ventas)
    ventas.close()

main()