a <- commandArgs(trailingOnly=TRUE)
s <- read.csv(a[1], fileEncoding="latin1", colClasses="character")
x <- s[s$Desagregacion=="León" & s$IND_NOMBRE_CONSTRUCTOR=="" & s$CVE_CLASE_INMUEBLE_g2=="" & s$Trimestre=="2",]
for(i in seq_len(nrow(x))) cat(x[i,1], round(as.numeric(x$Q50[i]),2), x$Avaluos[i], "\n")
