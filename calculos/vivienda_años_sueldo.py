"""DataClara · Vivienda en León · Años de sueldo para pagar una vivienda (sin crédito, sin gastar en nada más).
Entrada 1: SHF, respuesta de transparencia folio 340029000015926, CSV 340029000015926.csv (Subdirección de Análisis de Mercado).
Entrada 2: mediana del ingreso mensual por trabajo de los ocupados en la ciudad León (ENOE, INEGI), calculada con sueldo_leon_enoe.py.
Cálculo: años = Q50 del valor de avalúo / (mediana del ingreso mensual x 12)."""
import csv, sys
shf = sys.argv[1]
ING = {(2026,2): 10320.00, (2026,3): 10320.00}   # ENOE 2T y 3T-2026, calculada con sueldo_leon_enoe.py
rows = list(csv.reader(open(shf, encoding='latin1')))[1:]
def q50(anio, trim, constr='', clase=''):
    for r in rows:
        if int(r[0])==anio and int(r[1])==trim and r[2]==constr and r[3]==clase and r[4]=='León':
            return float(r[7]), int(float(r[9]))
for etiqueta, c, k in [('Todas', '', ''), ('Nueva', 'Nueva', ''), ('Usada', 'Usada', ''),
                       ('Económica - social', '', 'Económica - social'), ('Media - residencial', '', 'Media - residencial')]:
    p, n = q50(2026, 2, c, k)
    print(f'2T-2026 León {etiqueta:20s} Q50 ${p:,.2f} ({n:,} avalúos) -> {p/(ING[(2026,2)]*12):.2f} años de sueldo mediano')
for a in range(2020, 2027):
    p, n = q50(a, 2)
    print(f'{a} 2T León todas: Q50 ${p:,.2f}  avalúos {n:,}')
