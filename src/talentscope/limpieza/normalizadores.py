import re  # para separar las skills por / , |
"""Funciones puras de limpieza. Son las más fáciles de probar: ¡escribe tests!"""
import pandas as pd

from talentscope.config import DATA_REFERENCIA  # carpeta data/referencia


def normalizar_ciudad(texto):
    """Devuelve el nombre canónico de la ciudad: Bogotá, Medellín, Cali, Barranquilla o Remoto."""
    if pd.isna(texto):
        return None
    t = texto.strip().lower()
    # FIXME BUG-01: solo cubre algunos casos. Falla con "Bogotá D.C.", "MEDELLIN",
    # "medellín - Antioquia", "Santiago de Cali", "Teletrabajo"... (ver tests)
    if t == "bogota":
        return "Bogotá"
    if t == "medellin":
        return "Medellín"
    if t == "remoto":
        return "Remoto"
    return texto


def parsear_salario(texto):
    """
    Convierte el texto del salario en (minimo, maximo, moneda).

    Ejemplos esperados (HU-13):
        "$ 4.500.000 - 6.000.000 COP"   -> (4500000, 6000000, "COP")
        "$4.500.000"                    -> (4500000, 4500000, "COP")
        "USD 1,100 - 1,500 / mes"       -> (1100, 1500, "USD")
        "4,5 a 6,1 millones"            -> (4500000, 6100000, "COP")
        "A convenir"                    -> (None, None, None)
    """
    raise NotImplementedError("HU-13: pendiente")

def cargar_catalogo_skills(ruta=DATA_REFERENCIA / "catalogo_skills.xlsx") -> dict[str, str]:
    """Diccionario sinónimo en minúsculas -> nombre oficial."""
    cat = pd.read_excel(ruta)
    catalogo = {}
    for _, fila in cat.iterrows():
        oficial = fila["Skill canónico"]
        catalogo[oficial.lower()] = oficial  # el oficial también es sinónimo de sí mismo
        if pd.isna(fila["Sinónimos"]):  # NUEVO: si no hay sinónimos, pasamos a la siguiente fila
            continue
        for sinonimo in str(fila["Sinónimos"]).split(","):
            # guardamos el sinónimo limpio y en minúsculas apuntando al oficial
            catalogo[sinonimo.strip().lower()] = oficial
    return catalogo

def normalizar_skills(texto, catalogo: dict[str, str]) -> str | None:
    """'java / spring' -> 'Java|Spring Boot'."""
    if pd.isna(texto):
        return None
    # separamos por / , o | y quitamos espacios y partes vacías
    partes = [p.strip() for p in re.split(r"[/,|]", texto) if p.strip()]
    # 1. traducimos cada parte; si no está en el catálogo, queda como venía
    oficiales = [catalogo.get(p.lower(), p) for p in partes]
    # 2. quitamos repetidos sin perder el orden
    oficiales = list(dict.fromkeys(oficiales))
    # 3. unimos con "|"
    return "|".join(oficiales)