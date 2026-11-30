# A) El famoso torneo de tenis Rolan Garrón se disputa todos los años. Los resultados se
# guardan en un archivo resultados.csv. Este archivo tiene el siguiente formato:
# dia,participante1,puntos1_set1-2-3[-4-5], participante2,puntos2_set1-2-
# 3[-4-5]
# El archivo se guarda en forma secuencial, comenzando desde el día 1 del campeonato, por lo
# que queda ordenado por día. Los partidos se juegan al mejor de cinco sets, en caso de ganar los
# tres primeros, no hace falta jugar los dos que le siguen, es por lo que hay partidos de tres, de
# cuatro y de cinco sets.
# Ejemplo:
# 1,Jarry Nicolas,6-6-6,Dellien Hugo,4-4-2
# 1,Purcell Max,7-1-6-6,Thompson Jordan,5-6-4-4
# 2,Zapata Miralles,6-7-2-0-4,Schwartzman Diego,1-6-6-6-6
# etc…
# Se pide realizar un programa en Python que:
# Recorriendo una sola vez el archivo de resultados y sin cargarlo completamente en
# memoria, haga un corte por día, indicando: día, cantidad de partidos jugados, cantidad
# de set jugados.
# Con nuestro ejemplo sería:
# Día Partidos Sets
# 1 2 7
# 2 1 5


def leer(archivo):
    linea = archivo.readline()
    if linea:
        dia, participante1, puntos1, participante2, puntos2 = linea.strip().split(",")
        dia = int(dia)
    else:
        dia = participante1 = puntos1 = participante2 = puntos2 = None
    return dia, participante1, puntos1, participante2, puntos2


def procesar_archivo(archivo):
    dia, participante1, puntos1, participante2, puntos2 = leer(archivo)
    print("Dia\tPartidos\tSets")
    while dia != None:
        dia_actual = dia
        cant_partidos_jugados = 0
        total_sets = 0
        while dia != None and dia == dia_actual:
            cant_partidos_jugados += 1
            sets = puntos1.split("-")
            total_sets += len(sets)
            dia, participante1, puntos1, participante2, puntos2 = leer(archivo)
        print(f"{dia}\t{cant_partidos_jugados}\t{total_sets}")


def main():
    resultados = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/ejercicio-1-campus-resultados.csv")
    
    procesar_archivo(resultados)
    
    resultados.close()

main()