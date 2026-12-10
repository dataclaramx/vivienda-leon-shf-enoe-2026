# DataClara · Vivienda en León · Salario mínimo 2027 (Programa 1: Python)
# Fuente salario: Conasami, "Incremento a los Salarios Mínimos para 2027" (gob.mx, 7-dic-2026): ZSMG 315.04 -> 348.12 pesos diarios.
# Mensual: diario x 365 / 12 (mismo método del resolutivo cuarto del DOF 9-dic-2025).
V = 1230380.00      # valor típico (Q50) de avalúos en León, 2T-2026, SHF transparencia 340029000015926
S = 10320.00        # sueldo típico mensual, ocupados ciudad de León, ENOE 2T-2026
for anio, d in [(2026, 315.04), (2027, 348.12)]:
    m = d*365/12
    print(f"{anio}: diario {d:.2f} | mensual {m:,.2f} | años {V/(m*12):.4f} | sueldo típico - mínimo {S-m:,.2f}")
print(f"aumento 2027: {100*(348.12/315.04-1):.4f} %")
print(f"MIR + fijación: {(315.04+11.83)*1.065:.4f}")
