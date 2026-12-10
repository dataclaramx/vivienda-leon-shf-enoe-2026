# DataClara · Vivienda en León · Salario mínimo 2027 (Programa 2: R)
V <- 1230380; S <- 10320
for (x in list(c(2026,315.04), c(2027,348.12))) {
  m <- x[2]*365/12
  cat(sprintf("%d: diario %.2f | mensual %.2f | años %.4f | sueldo típico - mínimo %.2f\n", x[1], x[2], m, V/(m*12), S-m))
}
cat(sprintf("aumento 2027: %.4f %%\n", 100*(348.12/315.04-1)))
cat(sprintf("MIR + fijación: %.4f\n", (315.04+11.83)*1.065))
