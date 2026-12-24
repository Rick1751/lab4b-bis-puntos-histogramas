# Práctica guiada 4b-bis: puntos e histogramas del piloto Express (Python)
# Ejecutar desde la raíz del repositorio:
#   python scripts/practica_puntos_histogramas.py
# Requiere: pandas, numpy, matplotlib.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

AZUL, ORO = "#205080", "#8a6d1f"
COLORES = {"Laborable": AZUL, "Fin de semana": ORO}
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def resumir(datos, columna):
    """n, media, mediana, desviación, mínimo y máximo de las ventas por grupo."""
    return datos.groupby(columna)["ventas"].agg(["count", "mean", "median", "std", "min", "max"])


def ejes_puntos(ax, orden, titulo):
    ax.set_xticks(range(len(orden)), orden)
    ax.set_title(titulo)
    ax.set_xlabel("Tienda")
    ax.set_ylabel("Ventas diarias (USD)")
    ax.set_ylim(0, 4000)


def histograma(valores, bins, limites, nombre, marcar=False):
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.hist(valores, bins=bins, range=limites, color=AZUL, edgecolor="white")
    if marcar:
        media, mediana = valores.mean(), valores.median()
        ax.axvline(media, color=ORO, linewidth=2, label=f"Media: USD {media:.0f}")
        ax.axvline(mediana, color="black", linewidth=2, linestyle="--",
                   label=f"Mediana: USD {mediana:.0f}")
        ax.legend()
    ax.set_title(f"Distribución de ventas diarias ({bins} intervalos)")
    ax.set_xlabel("Ventas diarias (USD)")
    ax.set_ylabel("Días-tienda")
    ax.set_xlim(0, 4000)
    guardar(fig, nombre)


def main():
    # 1. Carga y verificación
    ventas = pd.read_csv("data/ventas_express.csv", parse_dates=["fecha"])
    print(ventas.shape)
    print(ventas.dtypes)
    print(ventas.head())
    print("Faltantes:", int(ventas.isna().sum().sum()))
    assert len(ventas) == 120
    assert (ventas.groupby("tienda").size() == 30).all()
    assert ventas["tipo_dia"].value_counts().to_dict() == {"Laborable": 80, "Fin de semana": 40}

    # ------------------------------------------------------------------
    # TODO 2: tablas resumen por tienda y por tipo_dia
    #         Columnas: count, mean, median, std, min, max.
    #         Verifica: 120 registros; 30 por tienda; 80 laborables + 40 de fin de semana.
    #         Pista: ventas.groupby("tienda")["ventas"].agg([...])
    # ------------------------------------------------------------------


    # ------------------------------------------------------------------
    # TODO 3: gráfico de puntos por tienda
    #         - Ordena las tiendas por mediana descendente.
    #         - Un punto por observación: ax.scatter(x + jitter, ventas)
    #         - Jitter reproducible: rng = np.random.default_rng(7)
    #           jitter = rng.uniform(-0.16, 0.16, size=len(ventas))
    #         - Marca la mediana de cada tienda con un segmento dorado (ax.hlines).
    #         - Título, xlabel "Tienda", ylabel "Ventas diarias (USD)", ylim (0, 4000).
    #         - Leyenda con la mediana; guardar "puntos_ventas_tienda".
    # ------------------------------------------------------------------


    # ------------------------------------------------------------------
    # TODO 4: los mismos puntos, coloreados por tipo_dia
    #         - Un color por tipo de día (AZUL laborable, ORO fin de semana).
    #         - Leyenda con el título "Tipo de día"; mismo orden de tiendas y mismo jitter.
    #         - Guardar "puntos_ventas_tipo_dia".
    # ------------------------------------------------------------------


    # ------------------------------------------------------------------
    # TODO 5: histogramas de 10 y 40 intervalos
    #         - Mismos límites en los dos: range=(ventas.min(), ventas.max()).
    #         - Título, xlabel "Ventas diarias (USD)", ylabel "Días", xlim (0, 4000).
    #         - Guardar "hist_bins10" y "hist_bins40".
    # ------------------------------------------------------------------


    # ------------------------------------------------------------------
    # TODO 6: histograma elegido (20 intervalos) con media y mediana
    #         - ax.axvline para la media (línea sólida) y la mediana (discontinua).
    #         - Leyenda con los valores redondeados.
    #         - Guardar "hist_bins20".
    # ------------------------------------------------------------------


    # ------------------------------------------------------------------
    # TODO 7: histograma por tipo de día (dos paneles)
    #         - fig, axes = plt.subplots(1, 2, sharex=True, sharey=True)
    #         - Mismos bins (20) y el mismo range en los dos paneles.
    #         - Una línea vertical con la mediana de cada grupo.
    #         - Guardar "hist_por_tipo_dia".
    # ------------------------------------------------------------------


    # ------------------------------------------------------------------
    # TODO 8: verificación final
    #         - Imprime los conteos por bin para 10, 20 y 40
    #           (np.histogram con el mismo range).
    #         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
    #         - Confirma que hay 6 gráficos en figuras/.
    # ------------------------------------------------------------------



if __name__ == "__main__":
    main()
