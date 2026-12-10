"""DataClara · Vivienda en León · Ingreso mensual de los ocupados en León (ENOE, INEGI).
Uso: python sueldo_leon_enoe.py ENOE_SDEMT326.csv
Cambio 25-nov-2026: filtros numericos (en 3T-2026 cd_a viene como '05'; en 2T-2026 como '5').
Filtros (criterio usual del INEGI para la población de 15 años y más):
 r_def='00' (entrevista completa), c_res en 1 o 3 (residente), 15<=eda<=98,
 clase2=1 (ocupados), cd_a=5 y cve_ent=11 (ciudad autorrepresentada León).
Ingreso: ingocup (ingreso mensual por trabajo, pesos). Factor: fac_tri.
Mediana ponderada solo con ingocup>0 (ingocup=0 incluye sin ingreso y no especificado)."""
import csv,sys
rows=[]; ocup=0.0; cero=0.0; n=0
with open(sys.argv[1],encoding='latin1') as f:
    r=csv.DictReader(f)
    for d in r:
        if int(d['cd_a'] or -1)!=5 or int(d['cve_ent'] or -1)!=11: continue  # numerico: en 3T-2026 el INEGI escribe '05'
        if int(d['r_def'] or -1)!=0: continue
        if int(d['c_res'] or -1) not in(1,3): continue
        e=int(d['eda'] or 0)
        if e<15 or e>98: continue
        if int(d['clase2'] or -1)!=1: continue
        w=float(d['fac_tri']); ing=float(d['ingocup'] or 0)
        ocup+=w; n+=1
        if ing>0: rows.append((ing,w))
        else: cero+=w
rows.sort(); tot=sum(w for _,w in rows); acc=0
for ing,w in rows:
    acc+=w
    if acc>=tot/2: med=ing; break
prom=sum(i*w for i,w in rows)/tot
print(f'registros ocupados: {n}')
print(f'ocupados (expandidos): {ocup:,.0f}')
print(f'con ingreso>0: {tot:,.0f}  sin ingreso o no especificado: {cero:,.0f} ({cero/ocup*100:.1f} %)')
print(f'mediana ingreso mensual: {med:,.2f}')
print(f'promedio ingreso mensual: {prom:,.2f}')
