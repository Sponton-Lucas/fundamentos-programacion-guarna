// 8) Implementar una funcion recursiva que determine si todos los elementos de un vector son positivos.
// debe devolver: 1-> todos positivos
// 0 -> existe algun negativo o cero
// ej: {4,8,2,7}
// devuelve: 1
// Cabecera: int todos_positivos(int v[], int n);

#include <stdio.h>

int todos_positivos(int v[], int n){
    int positivo = 1;
    if (n > 0){
        int ultima_pos = n-1;
        if (v[ultima_pos] <= 0)
            return 0;
        positivo = todos_positivos(v, ultima_pos);
    }
    return positivo;
}

int main(){
    int n = 5;
    int v[] = {4,-1,5,7,6};
    printf("%d\n", todos_positivos(v, n));
}

/* forma mas corta
int todos_positivos(int v[], int n){
    if (n == 0)
        return 1;

    if (v[n-1] <= 0)
        return 0;

    return todos_positivos(v, n-1);
}

*/