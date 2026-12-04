import pandas as pd

from talentscope.analisis.indicadores import salario_por_skill


def test_skill_con_pocas_ofertas_no_aparece():
    df = pd.DataFrame({
        "skills": ["SQL|Cobol", "SQL", "Python", "Python"],
        "salario_min": [20_000_000, 4_000_000, 5_000_000, 7_000_000],
        "salario_max": [20_000_000, 6_000_000, 5_000_000, 7_000_000],
        "moneda": ["COP"] * 4,
    })
    tabla = salario_por_skill(df, minimo_ofertas=2)
    assert "Cobol" not in tabla["skill"].tolist()
    assert tabla.iloc[0]["skill"] == "SQL"              # mediana de 20 y 5 millones = 12.5
    assert tabla.iloc[0]["salario_mediano"] == 12_500_000