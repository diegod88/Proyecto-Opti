
% PARAMETROS DE ENTRADA

int: P;             % Numero de plantas de producción
int: CD;            % Numero de centros de distribución potenciales
int: ZD;            % Numero de zonas de demanda
int: centros_max;   % Limite maximo de centros que pueden operar simultaneamente

% Conjuntos de índices (base 1)
set of int: I = 1..P;   % Plantas
set of int: J = 1..CD;  % Centros de distribución
set of int: K = 1..ZD;  % Zonas de demanda

% Parametros unidimensionales
array[K] of int: demandas;            % R_k 
array[I] of int: capacidades_plantas; % S_i 
array[J] of int: capacidades_cd;      % H_j 
array[J] of int: costos_fijos_cd;     % F_j

% Parmetros bidimensionales
array[I,J] of int: costos_transporte_p_cd;   % C_ij 
array[J,K] of int: costos_transporte_cd_zd;  % D_jk 

% Cota superior para las variables de flujo
int: demanda_total = sum(k in K)(demandas[k]);


% 2. VARIABLES DE DECISIÓN

% x[i,j] 
array[I,J] of var 0..demanda_total: x;

% y[j,k]
array[J,K] of var 0..demanda_total: y;

% z[j]
array[J] of var 0..1: z;



% RESTRICCIONES

% — Capacidad de las plantas
constraint forall(i in I)(
    sum(j in J)(x[i,j]) <= capacidades_plantas[i]
);

% — Conservacion de flujo en los centros de distribución
constraint forall(j in J)(
    sum(i in I)(x[i,j]) = sum(k in K)(y[j,k])
);

% — Capacidad de los centros y lógica de habilitación
constraint forall(j in J)(
    sum(k in K)(y[j,k]) <= capacidades_cd[j] * z[j]
);

%— Satisfaccion de la demanda
constraint forall(k in K)(
    sum(j in J)(y[j,k]) = demandas[k]
);

% — Limite máximo de centros operativos
constraint sum(j in J)(z[j]) <= centros_max;

% 4. FUNCION OBJETIVO
var int: costo_fijo               = sum(j in J)(costos_fijos_cd[j] * z[j]);
var int: costo_transporte_p_cd_total = sum(i in I, j in J)(costos_transporte_p_cd[i,j] * x[i,j]);
var int: costo_transporte_cd_zd_total = sum(j in J, k in K)(costos_transporte_cd_zd[j,k] * y[j,k]);

var int: Z = costo_fijo + costo_transporte_p_cd_total + costo_transporte_cd_zd_total;

solve minimize Z;



% SALIDA
output [
    "  Instancia : P=", show(P), "  CD=", show(CD), "  ZD=", show(ZD), "\n",
    "----------------------------------------------\n",
    "  Costo fijos apertura    : ", show(costo_fijo), "\n",
    "  Costo transporte P-CD  : ", show(costo_transporte_p_cd_total), "\n",
    "  Costo transporte CD-ZD : ", show(costo_transporte_cd_zd_total), "\n",
    "----------------------------------------------\n",
    "  COSTO TOTAL (Z)         : ", show(Z), "\n",
    "----------------------------------------------\n",
    "  Centros habilitados     : ",
        show([j | j in J where fix(z[j]) = 1]), "\n",
    "  Abiertos / max permitido: ",
        show(sum(j in J)(fix(z[j]))), " / ", show(centros_max), "\n"
];
