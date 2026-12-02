// Desarrolle una funcion recursiva que reciba:
// int v[], int n
// y devuelva la suma de todos los elementos positivos ubicados en posiciones pares del vector.

#include <stdio.h>

int suma_positivos_pos_pares(int v[], int n){
    if (n == 0)
        return 0;
    int suma = 0;
    int ultima_pos = n-1;
    if(v[ultima_pos] > 0 && ultima_pos % 2 == 0){
        suma += v[ultima_pos];
    }
    suma += suma_positivos_pos_pares(v, ultima_pos);
    return suma;
}

int main(){
    int n = 6;
    int v[] = {3,6,1,-1,8,-10};
    printf("La suma de los elementos positivos ubicados en posiciones pares del vector es: %d\n", suma_positivos_pos_pares(v, n));
    return 0;
}