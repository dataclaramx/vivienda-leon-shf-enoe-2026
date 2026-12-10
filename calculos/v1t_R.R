a <- commandArgs(TRUE)[1]
l <- readLines(a, encoding="latin1", warn=FALSE)
l <- iconv(l, "latin1", "UTF-8")
d <- read.csv(text=l, stringsAsFactors=FALSE, na.strings="")
names(d)[1] <- "Anio"
x <- d[d$Anio==2026 & d$Trimestre==1 & grepl("^Le", d$Desagregacion) & is.na(d$IND_NOMBRE_CONSTRUCTOR) & is.na(d$CVE_CLASE_INMUEBLE_g2),]
cat(sprintf("R 1T-2026 León todas: renglones %d, Q50 %.2f, avalúos %d\n", nrow(x), x$Q50, x$Avaluos))
