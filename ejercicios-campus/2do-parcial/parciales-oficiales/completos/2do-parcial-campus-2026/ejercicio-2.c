// Desarrollar una funcion recursiva en lenguaje C que reciba un vector de elementos enteros desordenados, la cantidad de 
// elementos , y un valor N. La funcion debe devolver la posicion del valor N si se encuentra en el vector, o de lo contrario
// debera devolver -1.
// Declare los tipos que considere convenientes, e invoque la funcion con un caso de prueba.


int devolver_pos(int v[], int n, int valor){
    if (n <= 0)
        return -1;
    int ultima_pos = n-1;
    if(v[ultima_pos] == valor)
        return ultima_pos;
    return devolver_pos(v, ultima_pos, valor);
}

int main(){
    int n = 6;
    int v[] = {4,7,2,4,8,10};
    int valor = 7;
    printf("%d", devolver_pos(v, n, valor));
    return 0;
}

// En mi caso de ejemplo al llamar a la funcion devolver_pos, deberia devolver la posicion "1", ya que el 8 se encuentra en la posicion
// 1 del vector
