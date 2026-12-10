"""Indicadores del Squad C: convierten los datos limpios en respuestas para el cliente."""
from pathlib import Path

import pandas as pd

from talentscope.config import DATA_PROCESSED, DATA_SAMPLE


def top_skills(ofertas: pd.DataFrame, n: int = 10) -> pd.DataFrame:  # HU-50
    # Separa las skills por "|" y deja una fila por cada skill
    skills = ofertas["skills"].dropna().str.split("|").explode().str.strip()
    # Cuenta en cuántas ofertas aparece cada skill y deja las n primeras
    tabla = skills.value_counts().head(n).rename_axis("skill").reset_index(name="ofertas")
    # Porcentaje sobre el total de OFERTAS (no sobre el total de skills)
    tabla["pct_ofertas"] = (tabla["ofertas"] / len(ofertas) * 100).round(1)
    return tabla


def skills_por_rol(ofertas: pd.DataFrame, n: int = 5) -> pd.DataFrame:  # HU-50
    # Una fila por cada pareja (oferta, skill)
    largo = ofertas.assign(skill=ofertas["skills"].str.split("|")).explode("skill")
    # Quita espacios para que " Git" y "Git" sean la misma skill
    largo["skill"] = largo["skill"].str.strip()
    # Cuenta cuántas ofertas piden cada skill dentro de cada rol
    conteo = largo.groupby(["rol", "skill"]).size().reset_index(name="ofertas")
    # Ordena: rol de A a Z y, dentro de cada rol, de más pedida a menos pedida
    conteo = conteo.sort_values(["rol", "ofertas"], ascending=[True, False])
    # Deja solo las n primeras de cada rol y reinicia el índice
    return conteo.groupby("rol").head(n).reset_index(drop=True)


def exportar_top_skills(n: int = 10) -> Path:  # HU-50
    # Lee las ofertas de ejemplo (luego será data/processed/ofertas.csv)
    ofertas = pd.read_csv(DATA_SAMPLE / "ofertas_sample.csv")
    tabla = top_skills(ofertas, n=n)
    # Crea la carpeta de salida si todavía no existe
    DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
    ruta = DATA_PROCESSED / "top_skills.xlsx"
    # index=False para que el Excel no lleve la columna 0, 1, 2...
    tabla.to_excel(ruta, index=False)
    return ruta


if __name__ == "__main__":
    print("Excel guardado en:", exportar_top_skills())