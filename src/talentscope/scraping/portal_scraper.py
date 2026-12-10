"""
Scraper del portal EmpleosTech.

Estado (Sprint 0, equipo anterior):
  - Descarga y parsea SOLO la primera página del listado.   -> ver HU-10
  - No entra al detalle de cada oferta (faltan skills).      -> ver HU-11
  - descargar() usa timeout y reintentos (BUG-04). Falta pausa entre peticiones.
"""
import time

import pandas as pd
import requests
from bs4 import BeautifulSoup

from talentscope.config import (DATA_PROCESSED, PORTAL_URL, REINTENTOS,
                                TIMEOUT_SEGUNDOS, USER_AGENT)

def descargar(url: str) -> str:
    for intento in range(1, REINTENTOS + 1):  # intento 1, 2, 3
        try:
            respuesta = requests.get(
                url,
                headers={"User-Agent": USER_AGENT},
                timeout=TIMEOUT_SEGUNDOS,  # máximo 10 s esperando
            )
            respuesta.raise_for_status()  # un 404 o 500 lanza un error
            respuesta.encoding = "utf-8"  # así las tildes salen bien
            return respuesta.text  # si todo salió bien, terminamos aquí
        except requests.exceptions.RequestException as error:
            print(f"Intento {intento} de {REINTENTOS} falló: {error}")
            time.sleep(intento)  # espera 1 s, luego 2 s, luego 3 s
    # Si llegamos aquí, los 3 intentos fallaron
    raise RuntimeError(
        f"No fue posible descargar la página después de {REINTENTOS} intentos."
    )


def parsear_listado(html: str) -> list[dict]:
    """Convierte el HTML de una página de listado en una lista de diccionarios."""
    soup = BeautifulSoup(html, "html.parser")
    ofertas = []
    for tarjeta in soup.select("article.oferta"):
        enlace = tarjeta.select_one("h2.titulo a")
        ofertas.append({
            "id_oferta": tarjeta["id"],
            "titulo": enlace.get_text(strip=True),
            "url_detalle": enlace["href"],
            "empresa": tarjeta.select_one(".empresa").get_text(strip=True),
            "ciudad": tarjeta.select_one(".ciudad").get_text(strip=True),
            "salario_texto": tarjeta.select_one(".salario").get_text(strip=True),
            "fecha_texto": tarjeta.select_one(".fecha").get_text(strip=True),
        })
    return ofertas


def scrapear(url_inicial: str = PORTAL_URL) -> pd.DataFrame:
    html = descargar(url_inicial)
    ofertas = parsear_listado(html)
    # TODO HU-10: seguir el enlace "Siguiente" hasta la última página.
    return pd.DataFrame(ofertas)


def guardar(df: pd.DataFrame) -> None:
    DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
    # TODO HU-15: deduplicar por id_oferta y no pisar el histórico.
    df.to_csv(DATA_PROCESSED / "ofertas_crudas.csv", index=False, encoding="utf-8")
