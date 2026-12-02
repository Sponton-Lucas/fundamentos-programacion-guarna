// 6) Implementar una funcion recursiva que busque un numero dentro de un vector.
// debe devolver:
// 1 -> si existe
// 0 -> si no existe
//ej: buscar({4,7,9,2},4,9)
// devuelve : 1
// Cabecera: int buscar(int v[], int n, int valor);

#include <stdio.h>

int buscar(int v[], int n, int valor){
    int encontrado;
    if (n > 0){
        int ultima_pos = n-1;
        if(v[ultima_pos] == valor)
            encontrado = 1;
        else
            encontrado = buscar(v, n-1, valor);
    }
    else
        encontrado = 0;
    return encontrado;
}

int main(){
    int n = 6;
    int v[] = {4,2,65,23,41,13};
    int valor = 13;
    int resultado = buscar(v, n, valor);
    printf("%d\n", resultado);
    return 0;
}

/* otra forma mas corta
int buscar(int v[], int n, int valor){
    if (n == 0)
        return 0;

    if (v[n-1] == valor)
        return 1;

    return buscar(v, n-1, valor);
}
*/