// 4) Implementar una funcion recursiva que cuente cuantos numeros pares hay en un vector.
// ej: vec= {2,7,8,5,4}
// resultado = 3
// Cabecera: int contar_pares(int v[], int n);


#include <stdio.h>

int contar_pares(int v[], int n){
    int resultado = 0;
    if ( n > 0 ){
        int ultima_pos = n-1;
        if (v[ultima_pos] % 2 == 0){
            resultado += 1;
        }
        resultado = resultado + contar_pares(v, ultima_pos);
    }
    return resultado;
}

int main(){
    int n = 7;
    int v[] = {2,14,4,12,6,10,8};
    int resultado = contar_pares(v, n);
    printf("Cantidad de numeros pares: %d\n", resultado);
    return 0;
}