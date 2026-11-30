# 2) Una facultad posee un archivo de alumnos inscriptos a materias.
# registro = 
# carrera: string[30]
# materia: string[30]
# alumno: string[30]
# El archivo esta ordenado por carrera, materia, alumno
# Se pide informar:
# Para cada materia : cantidad de alumnos inscriptos
# Para cada carrera: cantidad total de alumnos.
# Al finalizar:, carrera con mayor cantidad de inscriptos

def leer(archivo):
    linea = archivo.readline()
    if linea:
        carrera, materia, alumno = linea.strip().split(",")
    else:
        carrera = materia = alumno = None
    return carrera, materia, alumno

def procesar_inscriptos(inscriptos):
    carrera, materia, alumno = leer(inscriptos)
    cant_mayor_inscriptos = 0
    carrera_mayor_inscriptos = []
    while carrera is not None:
        carrera_actual = carrera
        cant_alumnos_carrera = 0
        
        while carrera is not None and carrera == carrera_actual:
            
            while carrera is not None and carrera == carrera_actual and materia is not None:
                materia_actual = materia
                cant_alumnos_materia = 0
                
                while carrera is not None and carrera == carrera_actual and materia is not None and materia == materia_actual:
                    cant_alumnos_materia += 1
                    
                    carrera, materia, alumno = leer(inscriptos)
                cant_alumnos_carrera += cant_alumnos_materia
                print(f"Cantidad de alumnos inscriptos en {materia_actual}: {cant_alumnos_materia}\n")
        print(f"Cantidad de alumnos en {carrera_actual}: {cant_alumnos_carrera}\n")
        if cant_alumnos_carrera > cant_mayor_inscriptos:
            cant_mayor_inscriptos = cant_alumnos_carrera
            carrera_mayor_incriptos = [carrera_actual]
        elif cant_alumnos_carrera == cant_mayor_inscriptos:
            carrera_mayor_incriptos.append(carrera_actual)
    print(f"Carrera/s con mayor cantidad de inscriptos:\n")
    for carrera in carrera_mayor_inscriptos:
        print(f"{carrera}")
    print(f"Con {cant_mayor_inscriptos} alumnos")

def main():
    inscriptos = open("inscripciones.csv")
    procesar_inscriptos(inscriptos)
    inscriptos.close()

main()