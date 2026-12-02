// 1) Implementar una funcion recursiva que calcule la suma de los primeros n numeros naturales.
// ej n=5, 1+2+3+4+5=15
// Cabecera: int suma_naturales(int n);

#include <stdio.h>

int suma_naturales(int n){
    int resultado = 0;
    if(n == 0)
        resultado = 0;
    else
        resultado = n + suma_naturales(n-1);
    return resultado;
}

int main(){
    int n = 1;
    int suma = suma_naturales(n);
    printf("El resultado de la suma es: %d\n", suma);
    return 0;
}