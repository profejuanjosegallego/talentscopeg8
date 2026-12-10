import pandas as pd

from talentscope.reportes.graficos import boxplot_salarios


def test_boxplot_salarios_crea_png(tmp_path):
    df = pd.DataFrame({
        "rol": ["A", "A", "B", "B"],
        "salario_mensual_cop": [3_000_000, 4_000_000, 6_000_000, 7_000_000],
    })
    ruta = boxplot_salarios(df, tmp_path)
    assert ruta.exists()
    assert ruta.suffix == ".png"