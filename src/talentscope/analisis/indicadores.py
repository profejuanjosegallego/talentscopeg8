"""Indicadores del Squad C: convierten los datos limpios en respuestas para el cliente."""
import pandas as pd

def salario_por_skill(ofertas: pd.DataFrame, minimo_ofertas: int = 5) -> pd.DataFrame:  # HU-54
    cop = ofertas[ofertas["moneda"] == "COP"].dropna(subset=["salario_min", "salario_max"])
    cop = cop.assign(salario_medio=(cop["salario_min"] + cop["salario_max"]) / 2)
    largo = cop.assign(skill=cop["skills"].str.split("|")).explode("skill")
    por_skill = largo.groupby("skill").agg(
        salario_mediano=("salario_medio", "median"),
        ofertas=("salario_medio", "size"),
    )
       # 1. Filtrar mínimo de ofertas
    por_skill = por_skill[
        por_skill["ofertas"] >= minimo_ofertas
    ]

    # 2. Ordenar de mayor salario a menor
    por_skill = por_skill.sort_values(
        by="salario_mediano",
        ascending=False
    )

    # 3. Convertir skill nuevamente en columna
    return por_skill.reset_index()