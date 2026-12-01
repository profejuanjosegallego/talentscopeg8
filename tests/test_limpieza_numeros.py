"""Tests para la limpieza de salarios y experiencia (HU-33)."""
import math

import pandas as pd
import pytest

from talentscope.limpieza.normalizadores import limpiar_experiencia, limpiar_salarios


# --- Los 2 tests del tutorial (no se cambian) ---
def test_limpiar_salarios():
    s = pd.Series(["$5.200.000", "5,5 millones", 7586721, "no sabe", None, "$12.627.092"])
    r = limpiar_salarios(s)
    assert r[0] == 5200000
    assert r[1] == 5500000
    assert r[2] == 7586721
    assert math.isnan(r[3]) and math.isnan(r[4])
    assert r[5] == 12627092


def test_limpiar_experiencia():
    s = pd.Series(["3 años", 7, "11 años", 5.0, None, "0 años"])
    assert limpiar_experiencia(s).tolist()[:4] == [3, 7, 11, 5]
    assert math.isnan(limpiar_experiencia(s)[4])
    assert limpiar_experiencia(s)[5] == 0


# --- Casos extra (uno por línea, para que se vea cuántos casos hay) ---
@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("$5.200.000", 5200000),
        ("5,5 millones", 5500000),
        ("$12.627.092", 12627092),
        (7586721, 7586721),
        ("$ 4.500.000", 4500000),
        ("1,1 millones", 1100000),
        ("6 millones", 6000000),
    ],
)
def test_salarios_casos_validos(entrada, esperado):
    assert limpiar_salarios(pd.Series([entrada]))[0] == esperado


@pytest.mark.parametrize("entrada", ["no sabe", None, "", "a convenir"])
def test_salarios_invalidos_quedan_nan(entrada):
    assert math.isnan(limpiar_salarios(pd.Series([entrada]))[0])


@pytest.mark.parametrize(
    "entrada, esperado",
    [("3 años", 3), ("0 años", 0), ("11 años", 11), (7, 7), (5.0, 5)],
)
def test_experiencia_casos_validos(entrada, esperado):
    assert limpiar_experiencia(pd.Series([entrada]))[0] == esperado


def test_experiencia_sin_numero_queda_nan():
    r = limpiar_experiencia(pd.Series(["sin experiencia", None]))
    assert r.isna().all()


def test_devuelven_serie_numerica_completa():
    s = pd.Series(["$5.200.000", "no sabe", "5,5 millones"])
    r = limpiar_salarios(s)
    assert len(r) == len(s)
    assert pd.api.types.is_numeric_dtype(r)
