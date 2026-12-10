# Programa 1 (módulo csv). Rango de valores de avalúo de León, 2T-2026, y años de sueldo típico.
# Entrada: SHF, respuesta a la solicitud de transparencia folio 340029000015926 (24-nov-2026), archivo 340029000015926.csv (Subdirección de Análisis de Mercado y Competitividad), sin modificar.
# Uso: python vivienda_rango_programa1.py ruta/340029000015926.csv
import csv, sys
SUELDO_ANUAL = 10320 * 12  # ENOE 2T-2026, mediana ingreso mensual ciudad León (calculada con sueldo_leon_enoe.py)
rows = list(csv.reader(open(sys.argv[1], encoding='latin1')))
for r in rows[1:]:
    if r[0] == '2026' and r[1] == '2' and r[4].startswith('Le') and r[2] == '' and r[3] == '':
        for nombre, i in [('Q25', 6), ('Q50', 7), ('Q75', 8), ('Promedio', 5)]:
            v = float(r[i]); print(nombre, round(v, 2), round(v / SUELDO_ANUAL, 2))
        print('Avaluos', r[9])
