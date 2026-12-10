import pandas as pd

from talentscope.analisis.indicadores import skills_por_rol, top_skills

OFERTAS = pd.DataFrame({
    "rol": ["Backend", "Backend", "Datos"],
    "skills": ["Git|SQL", "Git", "Python"],
})


def test_top_skills_cuenta_y_porcentaje():
    top = top_skills(OFERTAS, n=1)
    assert list(top.columns) == ["skill", "ofertas", "pct_ofertas"]
    assert top.iloc[0]["skill"] == "Git"
    assert top.iloc[0]["ofertas"] == 2
    assert top.iloc[0]["pct_ofertas"] == 66.7


def test_skills_por_rol():
    por_rol = skills_por_rol(OFERTAS, n=5)
    backend = por_rol[por_rol["rol"] == "Backend"]
    assert backend.iloc[0]["skill"] == "Git"