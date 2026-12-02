// 7) Implementar una funcion recursiva que sume solamente los multiplos de 3 almacenados en un vector.
// ej: vec= {3,7,9,10,12}
// resultado = 24
// Cabecera: int suma_multiplos3(int v[], int n);

#include <stdio.h>

int suma_multiplos3(int v[], int n){
    int suma = 0;
    if (n > 0){
        int ultima_pos = n-1;
        if (v[ultima_pos] % 3 == 0)
            suma += v[ultima_pos];
        suma += suma_multiplos3(v, n-1);
    }
    return suma;
}

int main(){
    int n = 5;
    int v[] = {3,7,9,10,12};
    int resultado = suma_multiplos3(v, n);
    printf("La suma de los multiplos de 3 es: %d\n", resultado);
    return 0;
}