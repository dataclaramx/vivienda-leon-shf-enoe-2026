# Graficas de Vivienda en Leon: lee el CSV original de la SHF, arma los Excel (con formulas visibles) y los PNG
import csv, sys, openpyxl, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from openpyxl.styles import Font
for f in ['Regular','Bold','SemiBold']: fm.fontManager.addfont(f'/usr/share/fonts/opentype/inter/Inter-{f}.otf')
plt.rcParams['font.family']='Inter'
BLUE='#2266B2'; GRAY='#9AA5B1'; INK='#1A2330'; MUTED='#5A6878'; GRID='#E3E8EE'; BG='#FCFCFB'
rows=list(csv.reader(open(sys.argv[1],encoding='latin1',newline='')))
H=rows[0]; D=[dict(zip(H,r)) for r in rows[1:]]
def g(a,t,col): return float([r for r in D if r['Desagregacion']=='León' and r['IND_NOMBRE_CONSTRUCTOR']=='' and r['CVE_CLASE_INMUEBLE_g2']=='' and r['Año']==a and r['Trimestre']==t][0][col])
SUELDO_ANUAL=10320*12
FUENTE_SHF='SHF, respuesta a la solicitud de transparencia folio 340029000015926 (24-nov-2026)'
def hoja_datos(wb):
    w=wb.create_sheet('Datos SHF (original)')
    for i,r in enumerate(rows):
        w.append(r if i==0 else r[:5]+[float(v) if v else None for v in r[5:]])
    return len(rows)
def SUMIF(col,a,t,n): return f"SUMIFS('Datos SHF (original)'!{col}2:{col}{n},'Datos SHF (original)'!A2:A{n},\"{a}\",'Datos SHF (original)'!B2:B{n},\"{t}\",'Datos SHF (original)'!E2:E{n},\"León\",'Datos SHF (original)'!C2:C{n},\"\",'Datos SHF (original)'!D2:D{n},\"\")"
def fmt(wb):
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row: c.font=Font(name='Arial',bold=(c.row==1))
# ---------- Grafica 1 ----------
q=[g('2026','2',c) for c in ('Q25','Q50','Q75')]; años=[v/SUELDO_ANUAL for v in q]
wb=openpyxl.Workbook(); ws=wb.active; ws.title='Grafica 1'; n=hoja_datos(wb)
ws.append(['Vivienda (León, abril a junio de 2026)','Columna SHF','Valor de avalúo (fórmula)','Sueldo típico anual','Años de sueldo íntegro (fórmula)'])
for i,(lab,col) in enumerate([('Una de cada cuatro vale esto o menos','G'),('La de en medio (valor típico)','H'),('Una de cada cuatro vale esto o más','I')],start=2):
    ws.append([lab,{'G':'Q25','H':'Q50','I':'Q75'}[col],'='+SUMIF(col,'2026','2',n),'=10320*12',f'=ROUND(C{i}/D{i},2)'])
ws.append([]); ws.append(['Fuentes: '+FUENTE_SHF+'. Sueldo típico mensual $10,320: INEGI, ENOE 2º trimestre de 2026 (microdatos). Cálculo: DataClara.'])
fmt(wb); wb.save('Grafica 1 - Años de sueldo por vivienda.xlsx')
fig,ax=plt.subplots(figsize=(11.8,6.6),dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
labs=['Una de cada cuatro\nvale esto o menos','La de en medio\n(valor típico)','Una de cada cuatro\nvale esto o más']
y=[2,1,0]; cols=[GRAY,BLUE,GRAY]
ax.barh(y,años,height=0.56,color=cols)
txt=['casi 7 años','casi 10 años','casi 17 años']; pesos=['856 mil pesos o menos','1 millón 230 mil pesos','2 millones 100 mil pesos o más']
for yy,a,t,p in zip(y,años,txt,pesos): ax.text(a+0.25,yy,f'{t}\n{p}',va='center',fontsize=12,color=INK,fontweight='semibold')
ax.set_yticks(y); ax.set_yticklabels(labs,fontsize=12,color=INK)
[s.set_visible(False) for s in ax.spines.values()]; ax.tick_params(length=0,colors=MUTED,labelsize=11)
ax.grid(axis='x',color=GRID,lw=0.8); ax.set_axisbelow(True); ax.set_xlim(0,24); ax.set_xlabel('Años de sueldo típico íntegro',color=MUTED,fontsize=11)
fig.text(0.06,0.92,'La vivienda típica en León vale casi 10 años de sueldo íntegro',fontsize=19,fontweight='bold',color=INK)
fig.text(0.06,0.855,'Años de sueldo típico (10 mil 320 pesos al mes) que equivalen al valor de avalúo, León, abril a junio de 2026',fontsize=11,color=MUTED)
fig.text(0.06,0.04,'Sueldo íntegro: sin gastar en nada más, sin crédito ni intereses. 1,970 avalúos.\nFuente: SHF, respuesta a solicitud de transparencia (24-nov-2026); INEGI, ENOE 2º trimestre de 2026, consultada el 24-nov-2026. Cálculo: DataClara.',fontsize=9.5,color=MUTED)
plt.subplots_adjust(left=0.2,right=0.97,top=0.80,bottom=0.2); fig.savefig('Grafica 1 - Años de sueldo por vivienda.png',facecolor=BG); plt.close()
# ---------- Grafica 2 ----------
Y=[str(a) for a in range(2020,2027)]; v=[g(a,'2','Q50') for a in Y]
wb=openpyxl.Workbook(); ws=wb.active; ws.title='Grafica 2'; n=hoja_datos(wb)
ws.append(['Año (abril a junio)','Valor típico de avalúo, pesos de cada año (fórmula)','Avalúos (fórmula)'])
for i,a in enumerate(Y,start=2): ws.append([int(a),'='+SUMIF('H',a,'2',n),'='+SUMIF('J',a,'2',n)])
ws.append([]); ws.append(['673 mil pesos de 2020 en pesos de 2026 (INPC nacional, promedio abril-junio: 145.496333 / 106.22)','=ROUND(B2*145.4963333/106.22,0)'])
ws.append([]); ws.append(['Fuentes: '+FUENTE_SHF+'. INPC: INEGI, consultado en Banxico SIE (CP155) el 24-nov-2026. Cálculo: DataClara.'])
fmt(wb); wb.save('Grafica 2 - Valor tipico 2020-2026.xlsx')
fig,ax=plt.subplots(figsize=(11.8,6.6),dpi=200); fig.patch.set_facecolor(BG); ax.set_facecolor(BG)
b=ax.bar(Y,[x/1e3 for x in v],width=0.62,color=[GRAY]*6+[BLUE],zorder=2)
def palabra(x):
    m=round(x/1e3)
    return f'{m} mil' if m<1000 else (f'1 millón {m-1000} mil' if m>1000 else '1 millón')
for bb,x in zip(b,v): ax.text(bb.get_x()+bb.get_width()/2,x/1e3-25,palabra(x).replace('1 millón ','1 millón\n'),ha='center',va='top',fontsize=11,color='white',fontweight='semibold',zorder=3)
real=672712.1*145.4963333/106.22
ax.axhline(real/1e3,color=INK,lw=1.2,ls=(0,(4,3)),zorder=1)
ax.text(-0.4,real/1e3+18,'921 mil: lo que valdrían los 673 mil de 2020 solo con la inflación',fontsize=10.5,color=INK,va='bottom')
[s.set_visible(False) for s in ax.spines.values()]; ax.tick_params(length=0,colors=MUTED,labelsize=11)
ax.grid(axis='y',color=GRID,lw=0.8); ax.set_axisbelow(True); ax.set_ylim(0,1450)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x,_: f'{x:,.0f}'.replace(',', ' '))); ax.set_ylabel('Miles de pesos de cada año',color=MUTED)
fig.text(0.06,0.92,'El valor típico subió 33.5 % más que la inflación desde 2020',fontsize=19,fontweight='bold',color=INK)
fig.text(0.06,0.855,'Valor típico de avalúo de las viviendas en León, de abril a junio de cada año, en pesos de cada año',fontsize=11,color=MUTED)
fig.text(0.06,0.04,'Las viviendas valuadas no son las mismas cada año. Inflación nacional (INPC, promedio de abril a junio).\nFuente: SHF, respuesta a solicitud de transparencia (24-nov-2026); INEGI, INPC, consultado en Banxico SIE el 24-nov-2026. Cálculo: DataClara.',fontsize=9.5,color=MUTED)
plt.subplots_adjust(left=0.08,right=0.97,top=0.80,bottom=0.17); fig.savefig('Grafica 2 - Valor tipico 2020-2026.png',facecolor=BG); plt.close()
print([round(a,2) for a in años], round(real))
