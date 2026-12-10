import pytest
from pathlib import Path

from talentscope.scraping.portal_scraper import descargar, parsear_listado

FIXTURES = Path(__file__).parent / "fixtures"


def test_parsear_listado_devuelve_20_ofertas():
    html = (FIXTURES / "listado_pagina1.html").read_text(encoding="utf-8")
    ofertas = parsear_listado(html)
    assert len(ofertas) == 20
    assert ofertas[0]["id_oferta"] == "ET-10450"
    assert ofertas[0]["titulo"] == "Desarrollador Python Junior"


def test_descargar_falla_con_mensaje_claro():
    # Puerto 9: nadie escucha ahí, así que todos los intentos fallan
    with pytest.raises(RuntimeError):
        descargar("http://127.0.0.1:9/no-existe.html")