#include <stdio.h>

// Escribir una funcion recursiva que reciba como parametro un array de enteros y su longitud n.
// La funcion debe devolver la suma de los valores pares que hay en el arreglo.

int suma_vector_recursiva_pares(int vector[], int n){
    int resultado;
    if( n <= 0)
        resultado = 0;
    else{
        if(vector[n-1] % 2 == 0)
            resultado = vector[n-1] + suma_vector_recursiva_pares(vector, n-1);
        else
            resultado = suma_vector_recursiva_pares(vector, n-1);
    }
    return resultado;
}

// version 2

int suma_vector_recursiva_pares2(int vector[], int n){
    int resultado = 0;
    if ( n > 0 ){
        int ultima_pos = n-1;
        if (vector[ultima_pos] % 2 == 0){
            resultado = resultado + vector[ultima_pos];
        }
        resultado = resultado + suma_vector_recursiva_pares2(vector, ultima_pos);
    }
    return resultado;
}