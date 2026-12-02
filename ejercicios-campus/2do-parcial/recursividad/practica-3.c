// Implementar una funcion recursiva que sume todos los elementos de un vector.
// ej: vec= {2,4,6,1}
// resultado = 13
// Cabecera: int suma_vector(int v[], int n);

#include <stdio.h>
int suma_vector(int v[], int n);

int suma_vector(int v[], int n){
    int resultado = 0;
    if (n > 0){
        resultado = v[n-1] + suma_vector(v, n-1);
    }
    return resultado;
}

int main(){
    int v[] = {2,4,6,12};
    int resultado = suma_vector(v, 4);
    printf("La suma de todos los elementos es: %d\n", resultado);
    return 0;
}