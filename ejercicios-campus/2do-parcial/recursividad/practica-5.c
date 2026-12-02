// 5) Implementar una funcion recursiva que obtenga el mayor valor almacenado en un vector.
// ej: vec = {8,3,25,10,7}
// resultado = 25
// Cabecera: int mayor_vector(int v[], int n);

#include <stdio.h>

int mayor_vector(int v[], int n){
    if (n == 1)
        return v[0];

    int mayor_resto = mayor_vector(v, n - 1);

    if (v[n - 1] > mayor_resto)
        return v[n - 1];
    else
        return mayor_resto;
}


int main(){
    int n = 5;
    int v[] = {2,6,10,7,3};
    int resultado = mayor_vector(v, n);
    printf("El mayor valor es: %d\n", resultado);
    return 0;
}


/*
Vector: [2, 6, 10, 7, 3]

n = 5
├─ último = 3
├─ mayor del resto = ?
│
└─ llama a n = 4

n = 4
├─ último = 7
├─ mayor del resto = ?
│
└─ llama a n = 3

n = 3
├─ último = 10
├─ mayor del resto = ?
│
└─ llama a n = 2

n = 2
├─ último = 6
├─ mayor del resto = ?
│
└─ llama a n = 1

n = 1
└─ devuelve 2

n = 2 → max(6, 2) = 6
n = 3 → max(10, 6) = 10
n = 4 → max(7, 10) = 10
n = 5 → max(3, 10) = 10
*/