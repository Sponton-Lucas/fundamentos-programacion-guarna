MAX_VALOR = 99999999

def leer(archivo):
    linea = archivo.readline()
    if linea:
        dia, equi_l, gol_l, equi_v, gol_v = linea.strip().split(",")
        dia = int(dia)
        equi_l = str(equi_l)
        gol_l = int(gol_l)
        equi_v = str(equi_v)
        gol_v = int(gol_v)
    else:
        dia = MAX_VALOR
        equi_l = None
        gol_l = 0
        equi_v = None
        gol_v = 0
    return dia, equi_l, gol_l, equi_v, gol_v

def procesar_mundial_mergeo(r1, r2, r3, resultado):
    dia1, equi_l1, gol_l1, equi_v1, gol_v1 = leer(r1)
    dia2, equi_l2, gol_l2, equi_v2, gol_v2 = leer(r2)
    dia3, equi_l3, gol_l3, equi_v3, gol_v3 = leer(r3)
    
    while dia1 != MAX_VALOR or dia2 != MAX_VALOR or dia3 != MAX_VALOR:
        dia_min = min(dia1, dia2, dia3)
        
        while dia1 == dia_min:
            resultado.write(f"{dia_min},{equi_l1},{gol_l1},{equi_v1},{gol_v1},2014\n")
            dia1, equi_l1, gol_l1, equi_v1, gol_v1 = leer(r1)
        while dia2 == dia_min:
            resultado.write(f"{dia_min},{equi_l2},{gol_l2},{equi_v2},{gol_v2},2018\n")
            dia2, equi_l2, gol_l2, equi_v2, gol_v2 = leer(r2)
        while dia3 == dia_min:
            resultado.write(f"{dia_min},{equi_l3},{gol_l3},{equi_v3},{gol_v3},2022\n")
            dia3, equi_l3, gol_l3, equi_v3, gol_v3 = leer(r3)
    return resultado

def generar_dicc(resultado):

    dicc = {}

    linea = resultado.readline()

    while linea:

        dia, local, gl, visitante, gv, mundial = linea.strip().split(",")

        gl = int(gl)
        gv = int(gv)

        if local not in dicc:
            dicc[local] = 0

        if visitante not in dicc:
            dicc[visitante] = 0

        if gl > gv:
            dicc[local] += 1

        elif gv > gl:
            dicc[visitante] += 1

        linea = resultado.readline()

    return dicc

def generar_lista(dicc):
    lista = []
    for pais in dicc:
        if dicc[pais] > 0:
            lista.append((pais, dicc[pais]))
    lista.sort(key=lambda x: x[1], reverse=True)
    return lista

def main():
    r1 = open("resultados_2014.csv")
    r2 = open("resultados_2018.csv")
    r3 = open("resultados_2022.csv")
    resultado = open("resultado.txt", "w")
    procesar_mundial_mergeo(r1, r2, r3, resultado)
    resultado.close()

    resultado = open("resultado.txt")
    dicc = generar_dicc(resultado)
    lista = generar_lista(dicc)
    resultado.close()
    
    