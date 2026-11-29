# B) Se tienen los resultados de la Eurocopa y la Copa América en dos archivos de texto con
# formato csv, llamados eurocopa.txt y copa_america.txt. Estos archivos tienen en cada
# línea, el resultado de un partido. Los campos son:
# dia,equipo_local,goles_local,equipo_visitante,goles_visitante
# Los archivos se guardaron en forma secuencial, comenzando desde el día 1 del campeonato, por
# lo que queda ordenado por día.
# Ejemplo:
# 1,Alemania,5,Escocia,1
# 2,Hungria,1,Suiza,3
# 2,Espania,3,Croacia,0
# 2,Italia,2,Albania,1
# etc…
# Se pide realizar un programa en Python que: recorriendo una sola vez los dos archivos y sin
# cargarlos completamente en memoria, los unifique (merge) en un único archivo ordenado por
# día, manteniendo el orden original y agregando un campo que indique de qué archivo es la línea
# que se está escribiendo (EUROCOPA o COPA AMERICA), ante igualdad de día, guardar en primer
# lugar los de la EUROCOPA.

def leer(archivo):
    linea = archivo.readline()
    if linea:
        dia, local, gol_local, visitante, gol_visitante = linea.strip().split(",")
        dia = int(dia)
        gol_local = int(gol_local)
        gol_visitante = int(gol_visitante)
    else:
        dia = local = gol_local = visitante = gol_visitante = None
    return dia, local, gol_local, visitante, gol_visitante

def procesar_archivos(europa, america, resultado):
    dia_e, equi_loc_e, gol_loc_e, equi_vis_e, gol_vis_e = leer(europa)
    dia_a, equi_loc_a, gol_loc_a, equi_vis_a, gol_vis_a = leer(america)
    while dia_e != None and dia_a != None:
        if dia_e < dia_a:
            resultado.write(f"{dia_e},{equi_loc_e},{gol_loc_e},{equi_vis_e},{gol_vis_e},EUROCOPA\n")
            dia_e, equi_loc_e, gol_loc_e, equi_vis_e, gol_vis_e = leer(europa)
        elif dia_e == dia_a:
            resultado.write(f"{dia_e},{equi_loc_e},{gol_loc_e},{equi_vis_e},{gol_vis_e},EUROCOPA\n")
            dia_e, equi_loc_e, gol_loc_e, equi_vis_e, gol_vis_e = leer(europa)
        else:
            resultado.write(f"{dia_a},{equi_loc_a},{gol_loc_a},{equi_vis_a},{gol_vis_a},COPA AMERICA\n")
            dia_a, equi_loc_a, gol_loc_a, equi_vis_a, gol_vis_a = leer(america)
    while dia_e != None:
        resultado.write(f"{dia_e},{equi_loc_e},{gol_loc_e},{equi_vis_e},{gol_vis_e},EUROCOPA\n")
        dia_e, equi_loc_e, gol_loc_e, equi_vis_e, gol_vis_e = leer(europa)
    while dia_a != None:
        resultado.write(f"{dia_a},{equi_loc_a},{gol_loc_a},{equi_vis_a},{gol_vis_a},COPA AMERICA\n")
        dia_a, equi_loc_a, gol_loc_a, equi_vis_a, gol_vis_a = leer(america)

def main():
    europa = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/ejercicio-2-campus-europa.csv")
    america = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/ejercicio-2-campus-america.csv")
    resultado = open("ejercicios-campus/2do-parcial/practica/csv-ejercicos/ejercicio-2-campus-resultado.csv", "w")
    procesar_archivos(europa, america, resultado)
    
    europa.close()
    america.close()
    resultado.close()

main()