// Desarrolle una funcion recursiva en C que reciba:
// int v[], int n, int numero
// y devuelva la cantidad de veces que aparece el numero en las posiciones impares del vector
// Declare los tipos necesarios e invocar la funcion con un caso de prueba.

#include <stdio.h>

int aparece_numero_en_impar(int v[], int n, int numero){
    if(n == 0)
        return 0;
    int cantidad = 0;
    int ultima_pos = n-1;
    if (v[ultima_pos] == numero && ultima_pos % 2 != 0){
        cantidad += 1;
    }
    cantidad += aparece_numero_en_impar(v, ultima_pos, numero);
    return cantidad;
}

int main(){
    int n = 8;
    int v[] = {2,5,7,5,8,9,5,5};
    int numero = 5;
    printf("El numero %d aparece %d\n veces en posiciones impares!",numero, aparece_numero_en_impar(v, n, numero));
    return 0;
}
