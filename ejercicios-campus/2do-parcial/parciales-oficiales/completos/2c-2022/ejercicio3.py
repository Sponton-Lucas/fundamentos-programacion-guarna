# luego de dos ciclos de burbujeo el vector esta de esta manera:
# [5,3,8,11,2,9,15,7,16] 
# ahora el siguiente ciclo analiza el 8 con el siguiente q es el 11, 8>11 false lo deja como esta y continua analizando el 
# 11 con el siguiente q es el 2, 11>2 True, entonces intercambia la posicion entre esos 2 valores..
# ahora el vector esta asi: 
# [5,3,8,2,11,9,15,7,16] y ahora vuelve a analizar con el valor q le sigue a la posicion actual donde esta el 11
# entonces 11>9 True intercambia lugar con el 9 y vuelve a analizar otra vez.. hasta que el mayor de los numeros de todo el vector quede
# quede en la posicion final del vector..
# El orden del algoritmo de O(n²)
