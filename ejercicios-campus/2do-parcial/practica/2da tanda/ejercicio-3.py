# 3) Una cadena de librerias posee un archivo maestro de libros
# libro = 
# codigo: entero
# titulo: string[50]
# stock: entero
# vendidos: entero
# El maestro esta ordenado por codigo
# Cada una de las 5 sucursales genera un archivo detalle:
# venta =
# codigo: entero
# cantidad: entero
# Los detalles estan ordenados por codigo
# Se pide actualizar el maestro:
# restando del stock las cantidades vendidas
# acumulando en vendidos la cantidad total vendida
# Luego informar:
# libro mas vendido
# cantidad total de ejemplares vendidos

def leer_libro(libros):
    linea = libros.readline()
    if linea:
        codigo, titulo, stock, vendidos = linea.strip().split(",")
        codigo = int(codigo)
        titulo = str(titulo)
        stock = int(stock)
        vendidos = int(vendidos)
    else:
        codigo = titulo = stock = vendidos = None
    return codigo, titulo, stock, vendidos

def leer_detalle(venta):
    linea = venta.readline()
    if linea:
        codigo, cantidad = linea.strip().split(",")
        codigo = int(codigo)
        cantidad = int(cantidad)
    else:
        codigo = cantidad = None
    return codigo, cantidad

def actualizar(libros, venta, libros_actualizados):
    codigo_l, titulo_l, stock_l, vendidos_l = leer_libro(libros)
    codigo_d, cantidad_d = leer_detalle(venta)
    mayor_cant_vendida = 0
    libro_mayor_vendido = []
    while codigo_l is not None:
        if codigo_l < codigo_d:
            codigo_l, titulo_l, stock_l, vendidos_l = leer_libro(libros)
        elif codigo_l == codigo_d:
            stock_l -= cantidad_d
            vendidos_l += cantidad_d
            if vendidos_l > mayor_cant_vendida:
                mayor_cant_vendida = vendidos_l
                libro_mayor_vendido = [titulo_l]
            elif vendidos_l == mayor_cant_vendida:
                libro_mayor_vendido.append(titulo_l)
            codigo_d, cantidad_d = leer_detalle(venta)
            libros_actualizados.write(f"{codigo_l},{titulo_l},{stock_l},{vendidos_l}\n")
        else:
            codigo_d, cantidad_d = leer_detalle(venta)
    print("Libro/s con mayor cantidad de ejemplares vendids:\n")
    for libr in libro_mayor_vendido:
        print(f"{libr}")
    print(f"Con {mayor_cant_vendida} libros vendidos.")

def main():
    libros = open("libros.csv")
    detalle = open("detalles.csv")
    libros_actualizados = open("libros_actualizado.csv", "w")
    actualizar(libros, detalle, libros_actualizados)
    libros.close()
    detalle.close()
    libros_actualizados.close()

main()