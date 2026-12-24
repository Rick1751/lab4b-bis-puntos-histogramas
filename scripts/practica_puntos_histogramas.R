# Práctica guiada 4b-bis: puntos e histogramas del piloto Express (R)
# Ejecutar desde la raíz del repositorio:
#   Rscript scripts/practica_puntos_histogramas.R
# Requiere: ggplot2, dplyr.

library(ggplot2)
library(dplyr)

AZUL <- "#205080"
ORO <- "#8a6d1f"

dir.create("figuras", showWarnings = FALSE)

guardar <- function(p, nombre, width = 7, height = 4.2) {
  ggsave(file.path("figuras", paste0(nombre, ".png")), p,
         width = width, height = height, dpi = 150, bg = "white")
}

resumir <- function(datos) {
  summarise(datos, n = n(), media = mean(ventas), mediana = median(ventas),
            desv = sd(ventas), minimo = min(ventas), maximo = max(ventas),
            .groups = "drop")
}

# 1. Carga y verificación
ventas <- read.csv("data/ventas_express.csv", encoding = "UTF-8")
str(ventas)
head(ventas)
cat("Faltantes:", sum(is.na(ventas)), "\n")
stopifnot(nrow(ventas) == 120,
          all(table(ventas$tienda) == 30),
          sum(ventas$tipo_dia == "Laborable") == 80,
          sum(ventas$tipo_dia == "Fin de semana") == 40)

# 2. Tablas resumen
resumen_tienda <- ventas |> group_by(tienda) |> resumir() |> arrange(desc(mediana))
print(as.data.frame(resumen_tienda), digits = 6)
print(as.data.frame(ventas |> group_by(tipo_dia) |> resumir()), digits = 6)
print(as.data.frame(resumir(ventas)), digits = 6)

# 3. Orden de tiendas y tipos de día
ventas$tienda <- factor(ventas$tienda, levels = resumen_tienda$tienda)
ventas$tipo_dia <- factor(ventas$tipo_dia, levels = c("Laborable", "Fin de semana"))
colores <- c("Laborable" = AZUL, "Fin de semana" = ORO)
jitter <- position_jitter(width = 0.16, height = 0, seed = 7)

# 4. Puntos por tienda
p <- ggplot(ventas, aes(tienda, ventas)) +
  geom_point(position = jitter, alpha = 0.65, color = AZUL) +
  stat_summary(fun = median, fun.min = median, fun.max = median,
               geom = "errorbar", width = 0.5, linewidth = 1.2, color = ORO) +
  labs(title = "Ventas diarias por tienda (un punto por día)",
       subtitle = "Línea dorada: mediana", x = "Tienda", y = "Ventas diarias (USD)") +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
guardar(p, "puntos_ventas_tienda")

# 5. Puntos por tipo de día
p <- ggplot(ventas, aes(tienda, ventas, color = tipo_dia)) +
  geom_point(position = jitter, alpha = 0.65) +
  scale_color_manual(values = colores) +
  labs(title = "Ventas diarias por tienda y tipo de día", color = "Tipo de día",
       x = "Tienda", y = "Ventas diarias (USD)") +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
guardar(p, "puntos_ventas_tipo_dia")

# 6 y 7. Histogramas con límites comunes; el de 20 intervalos marca media y mediana
limites <- range(ventas$ventas)
cortes <- function(b) seq(limites[1], limites[2], length.out = b + 1)

histograma <- function(b) {
  ggplot(ventas, aes(ventas)) +
    geom_histogram(breaks = cortes(b), fill = AZUL, color = "white", closed = "left") +
    labs(title = paste0("Distribución de ventas diarias (", b, " intervalos)"),
         x = "Ventas diarias (USD)", y = "Días-tienda") +
    coord_cartesian(xlim = c(0, 4000)) +
    theme_minimal()
}

guardar(histograma(10), "hist_bins10")
guardar(histograma(40), "hist_bins40")

media <- mean(ventas$ventas)
mediana <- median(ventas$ventas)
p <- histograma(20) +
  geom_vline(xintercept = media, color = ORO, linewidth = 1) +
  geom_vline(xintercept = mediana, linetype = "dashed", linewidth = 1) +
  labs(subtitle = sprintf("Línea dorada: media (USD %.0f). Línea discontinua: mediana (USD %.0f)",
                          media, mediana))
guardar(p, "hist_bins20")

# 8. Histograma por tipo de día
medianas <- ventas |> group_by(tipo_dia) |> summarise(mediana = median(ventas))
p <- ggplot(ventas, aes(ventas, fill = tipo_dia)) +
  geom_histogram(breaks = cortes(20), color = "white", closed = "left") +
  geom_vline(data = medianas, aes(xintercept = mediana), linetype = "dashed") +
  scale_fill_manual(values = colores, guide = "none") +
  facet_wrap(~ tipo_dia, ncol = 2) +
  labs(title = "Ventas diarias según el tipo de día",
       subtitle = "Línea discontinua: mediana de cada grupo",
       x = "Ventas diarias (USD)", y = "Días-tienda") +
  coord_cartesian(xlim = c(0, 4000), ylim = c(0, 30)) +
  theme_minimal()
guardar(p, "hist_por_tipo_dia", width = 9.2, height = 4)

# 9. Conteos por intervalo y días atípicos (regla de 1,5 x RIC dentro de cada grupo)
for (b in c(10, 20, 40)) {
  cat(b, "intervalos:", hist(ventas$ventas, breaks = cortes(b), right = FALSE,
                             include.lowest = TRUE, plot = FALSE)$counts, "\n")
}
columnas <- c("fecha", "dia_semana", "tienda", "tipo_dia", "ventas", "clientes")
print(head(ventas[order(ventas$ventas), columnas], 3))
print(head(ventas[order(-ventas$ventas), columnas], 3))
atipicos <- ventas |>
  group_by(tipo_dia) |>
  filter(ventas < quantile(ventas, 0.25) - 1.5 * IQR(ventas) |
           ventas > quantile(ventas, 0.75) + 1.5 * IQR(ventas)) |>
  ungroup()
print(as.data.frame(atipicos[, columnas]))

figuras <- c("puntos_ventas_tienda", "puntos_ventas_tipo_dia", "hist_bins10",
             "hist_bins20", "hist_bins40", "hist_por_tipo_dia")
stopifnot(all(file.exists(file.path("figuras", paste0(figuras, ".png")))))
cat("Listo: 6 gráficos en figuras/\n")
