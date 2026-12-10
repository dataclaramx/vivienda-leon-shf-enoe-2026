# Vivienda en León: años de sueldo para pagar una vivienda (SHF e INEGI, 2026)

**Pregunta:** Vivienda en León: ¿cuántos años de sueldo típico equivalen al valor típico de las viviendas con avalúo, de abril a junio de 2026?

**Nota publicada:** [La vivienda típica en León vale más de 9 años de sueldo íntegro](https://dataclara.substack.com/p/la-vivienda-tipica-en-leon-vale-mas?utm_source=github) (DataClara, 10 de diciembre de 2026).

Este repositorio tiene los programas, los resultados y la verificación para que cualquiera pueda repetir cada cifra de la nota.

## Fuentes

| Dato | Institución | Documento | Liga | Consulta |
|---|---|---|---|---|
| Valores de avalúo de León por trimestre (Q25, Q50, Q75, promedio y número de avalúos) | Sociedad Hipotecaria Federal (SHF) | Respuesta a la solicitud de transparencia folio **340029000015926**, archivo `340029000015926.csv` | Plataforma Nacional de Transparencia | 24-nov-2026 |
| Lista completa de avalúos de Guanajuato (segunda medición del valor típico) | SHF | Misma respuesta, archivo `avaluos.txt` | Plataforma Nacional de Transparencia | 24-nov-2026 |
| Ingreso mensual por trabajo de las personas ocupadas que viven en la ciudad León | INEGI | Encuesta Nacional de Ocupación y Empleo (ENOE), microdatos 2T-2026, tabla SDEMT226 | https://www.inegi.org.mx/programas/enoe/15ymas/#microdatos | 24-nov-2026 |
| Municipios de la ciudad León de la ENOE | INEGI | Cómo se hace la ENOE. Métodos y procedimientos, 3a ed. (2023), cuadro 3, p. 63 | https://www.inegi.org.mx/contenidos/inegi/spc/doc/bibliografia/ENOE_MP.pdf | 30-nov-2026 |
| INPC nacional, índice general quincenal | INEGI (vía Banco de México, SIE, cuadro CP155, serie SP8664) | Índice Nacional de Precios al Consumidor | https://www.banxico.org.mx/SieInternet/ | 24-nov-2026 |
| Salario mínimo 2026 | CONASAMI | Resolución publicada en el DOF el 9-dic-2025 | https://dof.gob.mx/nota_detalle.php?codigo=5775534&fecha=09/12/2025 | 26-nov-2026 |
| Salario mínimo 2027 | CONASAMI | Comunicado "Incremento a los Salarios Mínimos para 2027" y Tabla de Salarios Mínimos 2027 (7-dic-2026) | https://www.gob.mx/conasami/articulos/incremento-a-los-salarios-minimos-para-2027 | 8-dic-2026 |

**Los datos de la SHF no se incluyen en este repositorio.** No tienen una liga pública de descarga: se obtuvieron por solicitud de transparencia. Cualquier persona puede consultar la respuesta del folio 340029000015926 en la Plataforma Nacional de Transparencia o pedir la misma información. Con la huella SHA-256 se puede comprobar que el archivo es el mismo que usamos:

- `340029000015926.csv`: `7e4e8f323d2dc5c25e9ade8beda9bec775f3279d9b8c782b9fe7192b8fcbd215`

El Excel de verificación sí trae copiados, sin cambios, los renglones agregados de León del segundo trimestre (cuartiles, promedio y número de avalúos; no contiene avalúos individuales), para que se puedan ver las fórmulas.

Los microdatos de la ENOE se descargan de la liga oficial del INEGI.

## Método

1. Los archivos originales se usan tal como se descargan o se reciben, sin modificarlos.
2. **Valor típico de la vivienda:** la mediana (Q50) del valor de avalúo de León que reporta la SHF para el segundo trimestre (abril a junio) de cada año. Todas las viviendas: sin filtro de nueva o usada ni de clase.
3. **Sueldo típico:** mediana ponderada (factor `fac_tri`) del ingreso mensual por trabajo (`ingocup`) de las personas ocupadas de la ciudad León (`cd_a = 5`, `cve_ent = 11`), con entrevista completa (`r_def = 00`), residentes (`c_res` 1 o 3), de 15 a 98 años y ocupadas (`clase2 = 1`). Solo con ingreso mayor que cero: el 41.4 % de las personas ocupadas no reporta ingreso o reporta cero.
4. **Años de sueldo:** valor de la vivienda / (sueldo mensual × 12).
5. **Por encima de la inflación:** cambio del valor típico de 2T-2020 a 2T-2026 dividido entre el cambio del INPC nacional (promedio de las 6 quincenas de abril a junio de cada año).
6. **Salario mínimo mensual:** diario × 365 / 12, el mismo método de la resolución de la CONASAMI.

## Verificación con tres herramientas

Cada herramienta lee los archivos originales por separado.

| Cifra | Python | R | Excel con fórmulas |
|---|---|---|---|
| Sueldo típico mensual, ENOE 2T-2026 | 10,320 | 10,320 | 10,320 |
| Personas ocupadas sin ingreso o no especificado | 41.4 % | 41.4 % | 41.37 % |
| Q25 / Q50 / Q75 vivienda 2T-2026 | 856,000 / 1,230,380 / 2,101,158.17 | igual | igual |
| Promedio vivienda 2T-2026 | 1,795,351.57 | 1,795,351.57 | 1,795,351.57 |
| Años de sueldo Q25 / Q50 / Q75 / promedio | 6.91 / 9.94 / 16.97 / 14.50 | igual | igual |
| Años Q50 nueva / usada | 9.94 / 9.86 | igual | igual |
| Avalúos León 2T-2025 / 2T-2026 | 3,088 / 1,970 | igual | igual |
| Cambio del Q50, 2T-2020 a 2T-2026 | 82.9 % | 82.9 % | 82.9 % |
| Inflación nacional, 2T-2020 a 2T-2026 | 36.98 % | 36.98 % | 36.98 % |
| Vivienda por encima de la inflación | 33.5 % | 33.5 % | 33.53 % |
| Mediana de la lista completa de avalúos 2T-2026 / años | 1,169,000 / 9.44 | igual | igual |
| Q50 1T-2026 | 1,394,338.92 | 1,394,338.92 | 1,394,338.92 |
| Salario mínimo mensual 2026 / años | 9,582.47 / 10.70 | igual | igual |
| Salario mínimo mensual 2027 / años | 10,588.65 / 9.68 | igual | igual |

Las tres herramientas coinciden en todas las cifras de la nota. Además, un revisor independiente (otro agente de IA que no hizo el trabajo) recalculó las cifras de la SHF y revisó el texto frase por frase contra las fuentes.

| Herramienta | Archivos |
|---|---|
| Python | `calculos/sueldo_leon_enoe.py`, `vivienda_años_sueldo.py`, `vivienda_rango_programa1.py`, `vivienda_rango_programa2.py` (pandas), `serie_2T_python.py`, `verif_3cifras_python.py`, `v1t_python.py`, `sm2027_python.py` |
| R | `calculos/verificacion_vivienda_R.R` (salida en `resultados/salida_R_verificacion_vivienda.txt`), `serie_2T_R.R`, `verif_3cifras_R.R`, `v1t_R.R`, `sm2027_R.R` |
| Excel | `verificacion/Verificacion_Excel_formulas_vivienda.xlsx` (hoja `Resultados`) y `verificacion/Verificacion_Excel_formulas_salario_minimo_2027.xlsx` |

## Cómo repetir los cálculos

```bash
# 1. Comprobar la huella del CSV de la SHF
sha256sum 340029000015926.csv

# 2. Sueldo típico (ENOE 2T-2026, tabla SDEMT226 del zip del INEGI)
python calculos/sueldo_leon_enoe.py ENOE_SDEMT226.csv

# 3. Valores de vivienda y años de sueldo
python calculos/vivienda_rango_programa1.py 340029000015926.csv
python calculos/vivienda_rango_programa2.py 340029000015926.csv
python calculos/vivienda_años_sueldo.py 340029000015926.csv
python calculos/verif_3cifras_python.py 340029000015926.csv avaluos.txt

# 4. R (requiere readxl para el archivo del INPC)
Rscript calculos/verificacion_vivienda_R.R 340029000015926.csv ENOE_SDEMT226.csv CP155.xlsx

# 5. Salario mínimo
python calculos/sm2027_python.py
Rscript calculos/sm2027_R.R
```

Las gráficas se hacen con `calculos/graficas_vivienda.py` (matplotlib y la tipografía Inter).

## Hallazgos principales

- De abril a junio de 2026, la vivienda típica con avalúo en León vale 1 millón 230 mil pesos y el sueldo típico es de 10 mil 320 pesos al mes: casi 10 años de sueldo íntegro, sin gastar en nada más.
- Una de cada cuatro viviendas vale 856 mil pesos o menos (casi 7 años) y una de cada cuatro, 2 millones 100 mil o más (casi 17 años).
- Desde 2020, el valor típico de las viviendas con avalúo subió 33.5 % por encima de la inflación nacional.
- Con el salario mínimo de 2026 son más de 10 años y medio; con el de 2027, más de 9 años y medio.

![Años de sueldo por vivienda](graficas/grafica_1_años_de_sueldo_por_vivienda.png)

## Lo que estos datos no dicen

- El precio de venta: el avalúo es el valor que registra la SHF, no lo que se pagó.
- Cuánto paga una familia con crédito, enganche e intereses.
- El ingreso del hogar: el sueldo es de una sola persona.
- El sueldo típico no es un salario de nómina: es lo que la gente dice que gana con su trabajo, incluidas las personas que trabajan por su cuenta.
- Los sueldos son de las zonas urbanas de León, Purísima del Rincón y San Francisco del Rincón (así define la ciudad la ENOE); las viviendas son solo de León.
- Las viviendas con avalúo no son las mismas cada año: la comparación con 2020 muestra cómo cambió el valor de las viviendas valuadas, no cuánto subió una misma casa.
- En 2026 hay menos avalúos registrados (1,970 contra 3,088 en 2025). No pudimos confirmar la razón.
- La SHF no explicó cómo calcula su mediana; con la lista completa de avalúos sale un poco más baja (1 millón 169 mil).

## Licencia

- **Código** (`calculos/`): licencia MIT. Ver `LICENSE`.
- **Datos:** son de la SHF, el INEGI y la CONASAMI. Los resultados y las gráficas pueden usarse citando: "Fuente: SHF (transparencia, folio 340029000015926) e INEGI, ENOE 2T-2026. Cálculo: DataClara".

## Sobre cómo trabajamos

Usamos IA como herramienta para buscar documentos, procesar datos oficiales, ordenar ideas y sugerir cambios de redacción. Cada cifra se verificó contra el documento original. El texto es de DataClara.

**DataClara** · Cada cifra, con su fuente · [dataclara.substack.com](https://dataclara.substack.com/?utm_source=github) · dataclaracliente@gmail.com
