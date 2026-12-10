# Arma el Excel de la verificacion 3: copia los datos originales tal cual (sin calcular) y pone las formulas visibles
import csv, sys, openpyxl
from openpyxl.worksheet.formula import ArrayFormula
csv.field_size_limit(10**9)
wb=openpyxl.Workbook(); r0=wb.active; r0.title='Resultados'
w1=wb.create_sheet('CSV_SHF')
with open(sys.argv[1],encoding='latin1',newline='') as f:
    for i,row in enumerate(csv.reader(f)):
        if i>0:
            row=[row[0],row[1],row[2],row[3],row[4]]+[float(v) if v else None for v in row[5:]]
        w1.append(row)
n1=w1.max_row
w2=wb.create_sheet('AVALUOS'); w2.append(['FechaAvaluo','Cve_Estado','Cve_Municipio','Importe_Valor_Concluido'])
with open(sys.argv[2],encoding='utf-8-sig',newline='') as f:
    rd=csv.DictReader(f,delimiter='|',quoting=csv.QUOTE_NONE)
    for r in rd:
        try: imp=float(r['Importe_Valor_Concluido'])
        except: imp=None
        w2.append([r['FechaAvaluo'],r['Cve_Estado'],r['Cve_Municipio'],imp])
n2=w2.max_row
R=r0
R.append(['Cifra','Fórmula (ver celda B)','Valor esperado en el texto'])
R.append(['Avalúos León 2T-2025 (CSV SHF)',f'=SUMIFS(CSV_SHF!J2:J{n1},CSV_SHF!A2:A{n1},"2025",CSV_SHF!B2:B{n1},"2",CSV_SHF!E2:E{n1},"León",CSV_SHF!C2:C{n1},"",CSV_SHF!D2:D{n1},"")',3088])
R.append(['Avalúos León 2T-2026 (CSV SHF)',f'=SUMIFS(CSV_SHF!J2:J{n1},CSV_SHF!A2:A{n1},"2026",CSV_SHF!B2:B{n1},"2",CSV_SHF!E2:E{n1},"León",CSV_SHF!C2:C{n1},"",CSV_SHF!D2:D{n1},"")',1970])
cond=f'(AVALUOS!B2:B{n2}="11")*(AVALUOS!C2:C{n2}="020")*(LEFT(AVALUOS!A2:A{n2},7)>="2026-04")*(LEFT(AVALUOS!A2:A{n2},7)<="2026-06")'
R.append(['Avalúos León 2T-2026 (lista completa)',None,2315])
R['B4']=ArrayFormula('B4',f'=SUMPRODUCT({cond})')
R.append(['Mediana León 2T-2026 (lista completa)',None,1169000])
R['B5']=ArrayFormula('B5',f'=MEDIAN(IF({cond},AVALUOS!D2:D{n2}))')
R.append(['Años de sueldo típico (10,320 x 12)','=ROUND(B5/(10320*12),2)',9.44])
R.append(['Sueldo típico menos salario mínimo mensual','=ROUND(10320-9582.47,2)',737.53])
wb.save('Verificacion 3 Excel - cifras pendientes vivienda (30-nov-2026).xlsx')
print(n1,n2)
