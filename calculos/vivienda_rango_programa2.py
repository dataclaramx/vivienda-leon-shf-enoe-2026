# Programa 2 (pandas, independiente). Mismo cálculo que el programa 1.
import pandas as pd, sys
d = pd.read_csv(sys.argv[1], encoding='latin1')
d.columns = ['anio','trim','tipo','clase','desag','prom','q25','q50','q75','n']
t = d[(d.anio==2026)&(d.trim==2)&d.desag.str.startswith('Le')&d.tipo.isna()&d.clase.isna()].iloc[0]
a = 10320*12
for c in ['q25','q50','q75','prom']: print(c, round(t[c],2), round(t[c]/a,2))
print('n', t.n)
