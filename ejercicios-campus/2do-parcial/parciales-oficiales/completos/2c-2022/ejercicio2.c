int productoria(int v[], int n){
    if (n == 0)
        return 1;
    int ultima_pos = n-1;
    return v[ultima_pos] * productoria(v, ultima_pos);
}