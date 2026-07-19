% Proyecto.mzn - Modelo lineal para Minimización de Polarización (MinPol)
% Entrada: n, m, p, v, ce, ct, c, maxM

int: n;
int: m;
array[1..m] of int: p;
array[1..m] of float: v;
array[1..m] of float: ce;
float: ct;
array[1..m, 1..m] of float: c;
int: maxM;   % número máximo de movimientos permitidos

% Costo efectivo: incluye factor (1 + p[i]/n) y costo extra si el destino estaba vacío
array[1..m, 1..m] of float: costo_efectivo = array2d(1..m, 1..m,
    [ c[i,j] * (1.0 + int2float(p[i]) / int2float(n)) + 
      (if p[j] == 0 then ce[j] else 0.0 endif)
      | i in 1..m, j in 1..m ]
);

% Variables de decisión
array[1..m, 1..m] of var 0..n: x;       % movimientos de i a j
array[1..m] of var 0..n: q;             % distribución final
array[1..m] of var 0..1: med;           % med[k] = 1 si la mediana es la opinión k
array[1..m, 1..m] of var 0..n: z;       % z[i,k] = q[i] * med[k] (linealización)
var float: polarizacion;

% Restricciones

% 1. No mover más personas de las que hay en cada opinión inicial
constraint forall(i in 1..m) (
    sum(j in 1..m) (x[i,j]) <= p[i]
);

% 2. No moverse a la misma opinión (x[i,i] = 0)
constraint forall(i in 1..m) (
    x[i,i] = 0
);

% 3. Cálculo de la distribución final
constraint forall(j in 1..m) (
    q[j] = p[j] - sum(i in 1..m) (x[j,i]) + sum(i in 1..m) (x[i,j])
);

% 4. Restricción de costo total (usa el costo_efectivo con factor)
constraint 
    sum(i in 1..m, j in 1..m) (costo_efectivo[i,j] * x[i,j]) <= ct;

% 5. Restricción de número máximo de movimientos.
%    Mover una persona de i a j cuenta como |j - i| movimientos.
constraint
    sum(i in 1..m, j in 1..m) (abs(j - i) * x[i,j]) <= maxM;

% 6. Selección exactamente una mediana
constraint sum(k in 1..m) (med[k]) = 1;

% 7. Condiciones de mediana (usando Big-M)
int: M = 2 * n;
constraint forall(k in 1..m) (
    2 * sum(i in 1..k-1) (q[i]) <= n - 1 + M * (1 - med[k])
);
constraint forall(k in 1..m) (
    2 * sum(i in 1..k) (q[i]) >= n - M * (1 - med[k])
);

% 8. Linealización de z[i,k] = q[i] * med[k]
constraint forall(i in 1..m, k in 1..m) (
    z[i,k] <= n * med[k] /\
    z[i,k] <= q[i] /\
    z[i,k] >= q[i] - n * (1 - med[k]) /\
    z[i,k] >= 0
);

% 9. Cálculo de la polarización
constraint polarizacion = sum(i in 1..m, k in 1..m) (
    abs(v[i] - v[k]) * z[i,k]
);

% Función objetivo: minimizar polarización
solve minimize polarizacion;

% Salida
output [
    "Movimientos (x):\n"
] ++ [
    if j == 1 then (if i == 1 then "" else "\n" endif) else " " endif ++ show(x[i,j])
    | i in 1..m, j in 1..m
] ++ [
    "\nDistribución final (q): ", show(q),
    "\nMediana (índice): ", show(sum(k in 1..m) (k * med[k])),
    "\nValor de la mediana: ", show(sum(k in 1..m) (v[k] * med[k])),
    "\nMovimientos totales: ", show(sum(i in 1..m, j in 1..m) (abs(j - i) * x[i,j])),
    "\nCosto total: ", show(sum(i in 1..m, j in 1..m) (costo_efectivo[i,j] * x[i,j])),
    "\nPolarización: ", show(polarizacion), "\n"
];