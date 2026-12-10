# Verificacion 2 (R base, independiente de Python) - 3 cifras pendientes de vivienda
args <- commandArgs(trailingOnly=TRUE)
shf <- read.csv(args[1], fileEncoding="latin1", stringsAsFactors=FALSE, colClasses="character")
s <- shf[shf$Desagregacion=="León" & shf$IND_NOMBRE_CONSTRUCTOR=="" & shf$CVE_CLASE_INMUEBLE_g2=="" & shf$Trimestre=="2" & shf[["Año"]] %in% c("2025","2026"), c(1,10,8)]
print(s)
av <- read.table(args[2], sep="|", header=TRUE, quote="", comment.char="", fill=TRUE, colClasses="character", fileEncoding="UTF-8-BOM")
mes <- substr(av$FechaAvaluo,1,7)
x <- as.numeric(av$Importe_Valor_Concluido[av$Cve_Municipio=="020" & av$Cve_Estado=="11" & mes>="2026-04" & mes<="2026-06"])
cat("Lista completa 2T-2026 n", length(x), "mediana", median(x), "años", round(median(x)/(10320*12),2), "\n")
cat("Diferencia", round(10320-9582.47,2), "\n")
