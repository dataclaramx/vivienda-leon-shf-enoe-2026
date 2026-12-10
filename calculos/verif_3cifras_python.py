# Verificacion 1 (Python, modulo csv, sin pandas) - 3 cifras pendientes de vivienda
import csv, statistics, sys
csv.field_size_limit(10**9)
csv_shf, txt_av = sys.argv[1], sys.argv[2]
# 1) Avaluos 2T-2025 y 2T-2026 en el CSV agregado de la SHF (Leon, todas)
with open(csv_shf, encoding='latin1', newline='') as f:
    for r in csv.DictReader(f):
        if r['Desagregacion']=='León' and r['IND_NOMBRE_CONSTRUCTOR']=='' and r['CVE_CLASE_INMUEBLE_g2']=='' and r['Trimestre']=='2' and r['Año'] in ('2025','2026'):
            print('CSV', r['Año'], 'T2 avaluos', r['Avaluos'], 'Q50', r['Q50'])
# 2) Mediana con la lista completa (avaluos.txt), Leon 020, FechaAvaluo abr-jun 2026
vals=[]
with open(txt_av, encoding='utf-8-sig', newline='') as f:
    for r in csv.DictReader(f, delimiter='|', quoting=csv.QUOTE_NONE):
        if r['Cve_Municipio']=='020' and r['Cve_Estado']=='11' and '2026-04'<=r['FechaAvaluo'][:7]<='2026-06':
            vals.append(float(r['Importe_Valor_Concluido']))
m=statistics.median(vals)
print('Lista completa 2T-2026 n', len(vals), 'mediana', m, 'años', round(m/(10320*12),2))
# 3) Diferencia sueldo tipico vs salario minimo mensual (DOF 9-dic-2025)
print('Diferencia', round(10320-9582.47,2))
