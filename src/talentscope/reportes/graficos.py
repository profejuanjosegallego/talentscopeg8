"""Gráficos del proyecto (Squad D). Se guardan como PNG, sin abrir ventanas."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


def boxplot_salarios(encuestas, carpeta: Path) -> Path:  # HU-81
    # Roles ordenados por la mediana de su salario (de menor a mayor)
    orden = encuestas.groupby("rol")["salario_mensual_cop"].median().sort_values().index
    datos = [encuestas.loc[encuestas["rol"] == r, "salario_mensual_cop"] / 1_000_000 for r in orden]
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.boxplot(datos, orientation="horizontal", tick_labels=list(orden))
    # Título, eje en millones de pesos y fuente de los datos
    ax.set_title("Salarios mensuales por rol (ordenados por mediana)")
    ax.set_xlabel("Millones de pesos (COP)")
    fig.text(0.01, -0.02, "Fuente: encuestas salariales (encuestas_sample.csv)", fontsize=8)
    ruta = Path(carpeta) / "salarios_por_rol.png"
    fig.savefig(ruta, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return ruta