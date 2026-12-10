# DataClara · Vivienda en León · Verificación independiente en R (30-nov-2026)
# Uso: Rscript verificacion_vivienda_R.R <SHF 340029000015926.csv> <ENOE_SDEMT226.csv> <Banxico CP155 xlsx>
args <- commandArgs(trailingOnly = TRUE)
library(readxl)
cat("== 1) SHF, León, todas las viviendas\n")
shf <- read.csv(args[1], encoding = "latin1", stringsAsFactors = FALSE, na.strings = "")
names(shf) <- c("anio","trim","tipo","clase","desag","prom","q25","q50","q75","n")
leon <- shf[grepl("^Le", shf$desag) & is.na(shf$tipo) & is.na(shf$clase) & shf$trim == 2, ]
print(leon[, c("anio","prom","q25","q50","q75","n")], row.names = FALSE)
r26 <- leon[leon$anio == 2026, ]; r20 <- leon[leon$anio == 2020, ]
cat(sprintf("Cambio Q50 2T-2020 a 2T-2026: %.1f %%\n", (r26$q50 / r20$q50 - 1) * 100))
nu <- shf[grepl("^Le", shf$desag) & shf$anio == 2026 & shf$trim == 2 & !is.na(shf$tipo), c("tipo","q50","prom")]
print(nu, row.names = FALSE)

cat("\n== 2) ENOE 2T-2026, ciudad León\n")
e <- read.csv(args[2], encoding = "latin1", stringsAsFactors = FALSE)
names(e) <- tolower(names(e))
num <- function(x) suppressWarnings(as.numeric(x))
s <- e[num(e$cd_a) == 5 & num(e$cve_ent) == 11 & num(e$r_def) == 0 & num(e$c_res) %in% c(1,3) &
       num(e$eda) >= 15 & num(e$eda) <= 98 & num(e$clase2) == 1, ]
s <- s[!is.na(s$fac_tri), ]
w <- num(s$fac_tri); ing <- num(s$ingocup); ing[is.na(ing)] <- 0
con <- ing > 0
o <- order(ing[con]); iv <- ing[con][o]; wv <- w[con][o]
med <- iv[which(cumsum(wv) >= sum(wv) / 2)[1]]
cat(sprintf("registros: %d · ocupados expandidos: %.0f\n", nrow(s), sum(w)))
cat(sprintf("sin ingreso o no especificado: %.1f %%\n", sum(w[!con]) / sum(w) * 100))
cat(sprintf("mediana ingreso mensual: %.2f\n", med))
anual <- med * 12

cat("\n== 3) Años de sueldo típico\n")
for (c in c("q25","q50","q75","prom")) cat(sprintf("%s %.2f -> %.2f años\n", c, r26[[c]], r26[[c]] / anual))
for (i in seq_len(nrow(nu))) cat(sprintf("%s Q50 -> %.2f años\n", nu$tipo[i], nu$q50[i] / anual))

cat("\n== 4) INPC nacional (Banxico CP155), promedio abril-junio\n")
x <- read_excel(args[3], col_names = FALSE)
x <- as.data.frame(x)
fechas <- suppressWarnings(as.Date(as.numeric(x[[1]]), origin = "1899-12-30"))
if (all(is.na(fechas))) fechas <- suppressWarnings(as.Date(x[[1]]))
vals <- suppressWarnings(as.numeric(x[[2]]))
ok <- !is.na(fechas) & !is.na(vals)
d <- data.frame(f = fechas[ok], v = vals[ok])
p2T <- function(y) mean(d$v[format(d$f, "%Y") == y & as.integer(format(d$f, "%m")) %in% 4:6])
n2T <- function(y) sum(format(d$f, "%Y") == y & as.integer(format(d$f, "%m")) %in% 4:6)
a20 <- p2T("2020"); a26 <- p2T("2026")
cat(sprintf("2T-2020 %.4f (%d quincenas) · 2T-2026 %.4f (%d quincenas)\n", a20, n2T("2020"), a26, n2T("2026")))
inf <- a26 / a20 - 1
cat(sprintf("Inflación: %.2f %% · Vivienda real: %.1f %% · $%.0f de 2020 en pesos de 2026\n",
            inf * 100, ((r26$q50 / r20$q50) / (1 + inf) - 1) * 100, r20$q50 * (1 + inf)))

cat("\n== 5) Salario mínimo 2026 (DOF 9-dic-2025)\n")
sm <- 315.04 * 365 / 12
cat(sprintf("mensual %.2f · años %.2f\n", sm, r26$q50 / (sm * 12)))
