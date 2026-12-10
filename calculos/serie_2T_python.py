import csv,sys
for r in csv.DictReader(open(sys.argv[1],encoding='latin1',newline='')):
    if r['Desagregacion']=='León' and r['IND_NOMBRE_CONSTRUCTOR']=='' and r['CVE_CLASE_INMUEBLE_g2']=='' and r['Trimestre']=='2':
        print(r['Año'], round(float(r['Q50']),2), r['Avaluos'])
