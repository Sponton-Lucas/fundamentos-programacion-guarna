#include <stdio.h>
#include <stdlib.h>

int factorial(int n);
int factorial_recursivo(int n);
int suma(int v[], int n);
int suma_recursivo(int v[], int n);
int suma_recursivo2(int v[], int n);
int fibo(int n);

int main(){
    int valor = 7;
    printf("Fibonacci de %d es: %d\n", valor, fibo(valor));
    /*
    int vec[] = {5, 8, 1, 3, 4, 7, 6};
    int vec2[] = {3};
    printf("La suma de los elementos del vector es: %d\n", suma_recursivo2(vec, 7));
    
    int valor = 5;
    printf("El factorial de %d es: %d\n", valor, factorial_recursivo(valor));
    */
    return 0;
}

int factorial(int n){
    int i;
    int resultado = 1;
    for(i=n;i>0; i--){
        resultado = resultado * i;
    }
    return resultado;
}

int factorial_recursivo(int n){
    int resultado;
    if(n == 0)
        resultado = 1;
    else
        resultado = n * factorial_recursivo(n-1);
    return resultado;
}

/*
 * Precondicion: n > 0 y v tiene que estar lleno con valores enteros
 *POSCONDICION: devuelve la sumatoria de todos los elementos del vector
*/

int suma(int v[], int n){
    int resultado = 0;
    int i;
    for(i=0; i<n; i++)
        resultado = resultado + v[i];
    return resultado;
}

int suma_recursivo(int v[], int n){
    int resultado;
    if (n <= 0) // caso base
        resultado = 0;
    else // caso generico
        resultado = v[n-1] + suma_recursivo(v, n-1);
    return resultado;
}

int suma_recursivo2(int v[], int n){
    int resultado = 0; // caso base
    if (n > 0) // caso generico
        resultado = v[n-1] + suma_recursivo(v, n-1);
    return resultado;
}

int fibo(int n){
    int resultado;
    if(n == 0  || n == 1)
        resultado = n;
    else
        resultado = fibo(n-1) + fibo(n-2);
    
    return resultado;
}