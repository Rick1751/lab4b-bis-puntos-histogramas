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

    # 2. Tablas resumen
    por_tienda = resumir(ventas, "tienda").sort_values("median", ascending=False)
    print(por_tienda.round(1))
    print(resumir(ventas, "tipo_dia").round(1))
    print(ventas["ventas"].agg(["count", "mean", "median", "std", "min", "max"]).round(1))

    # 3. Puntos por tienda, ordenadas por mediana
    orden = por_tienda.index.tolist()
    x = ventas["tienda"].map({t: i for i, t in enumerate(orden)}).to_numpy()
    rng = np.random.default_rng(7)  # misma semilla, mismo jitter
    xj = x + rng.uniform(-0.16, 0.16, size=len(ventas))

    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.scatter(xj, ventas["ventas"], color=AZUL, alpha=0.65)
    posiciones = np.arange(len(orden))
    ax.hlines(por_tienda["median"], posiciones - 0.25, posiciones + 0.25,
              color=ORO, linewidth=3, label="Mediana")
    ejes_puntos(ax, orden, "Ventas diarias por tienda (un punto por día)")
    ax.legend()
    guardar(fig, "puntos_ventas_tienda")

    # 4. Puntos por tipo de día
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.scatter(xj, ventas["ventas"], c=ventas["tipo_dia"].map(COLORES), alpha=0.65)
    ejes_puntos(ax, orden, "Ventas diarias por tienda y tipo de día")
    marcas = [Line2D([], [], marker="o", linestyle="", color=c, label=t) for t, c in COLORES.items()]
    ax.legend(handles=marcas, title="Tipo de día")
    guardar(fig, "puntos_ventas_tipo_dia")

    # 5 y 6. Histogramas con límites comunes; el de 20 intervalos marca media y mediana
    valores = ventas["ventas"]
    limites = (valores.min(), valores.max())
    for bins in (10, 20, 40):
        histograma(valores, bins, limites, f"hist_bins{bins}", marcar=bins == 20)

    # 7. Histograma por tipo de día
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4), sharex=True, sharey=True)
    for ax, (tipo, color) in zip(axes, COLORES.items()):
        grupo = ventas.loc[ventas["tipo_dia"] == tipo, "ventas"]
        ax.hist(grupo, bins=20, range=limites, color=color, edgecolor="white")
        ax.axvline(grupo.median(), color="black", linestyle="--",
                   label=f"Mediana: USD {grupo.median():.0f}")
        ax.set_title(f"{tipo} (n = {len(grupo)})")
        ax.set_xlabel("Ventas diarias (USD)")
        ax.legend(fontsize=8)
    axes[0].set_ylabel("Días-tienda")
    axes[0].set_xlim(0, 4000)
    axes[0].set_ylim(0, 30)
    fig.suptitle("Ventas diarias según el tipo de día")
    guardar(fig, "hist_por_tipo_dia")

    # ------------------------------------------------------------------
    # TODO 8: verificación final
    #         - Imprime los conteos por bin para 10, 20 y 40
    #           (np.histogram con el mismo range).
    #         - Imprime los 3 valores más bajos y los 3 más altos con su fecha.
    #         - Confirma que hay 6 gráficos en figuras/.
    # ------------------------------------------------------------------



if __name__ == "__main__":
    main()
