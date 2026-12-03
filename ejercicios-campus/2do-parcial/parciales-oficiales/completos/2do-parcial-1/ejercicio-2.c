// 2) Desarrollar una funcion recursiva en lenguaje C que reciba un vector de elementos enteros desordenados, la cantidad
// de elementos y un valor N. La funcion debe devolver la cantidad de valores iguales a N que se encuentren en posiciones
// pares en el vector. Declare los tipos que considere convenientes, e invoque la funcion con un caso de prueba.

int cant_igual_en_pares(int v[], int n, int valor){
    if (n == 0)
        return 0;
    int ultima_pos = n-1;
    int cantidad_iguales = 0;
    if (v[ultima_pos] == valor && ultima_pos % 2 == 0)
        cantidad_iguales += 1;
    cantidad_iguales += cant_igual_en_pares(v, ultima_pos, valor);
    return cantidad_iguales;
}