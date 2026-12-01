"""Funciones puras de limpieza. Son las más fáciles de probar: ¡escribe tests!"""
import pandas as pd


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

def limpiar_salarios(serie: pd.Series) -> pd.Series:
    """'$5.200.000' -> 5200000, '5,5 millones' -> 5500000. Lo que no se entiende queda NaN."""
    # Camino 1: lo que ya es número (7586721) se queda igual
    ya_numero = pd.to_numeric(serie, errors="coerce")
    texto = serie.astype(str).str.lower()

    # Camino 2: formato pesos -> quita '$', puntos y espacios ('$5.200.000' -> 5200000)
    pesos = pd.to_numeric(texto.str.replace(r"[$.\s]", "", regex=True), errors="coerce")

    # Camino 3: formato millones ('5,5 millones' -> 5.5 * 1_000_000)
    # ([\d,]+) = uno o más dígitos o comas; \s* = espacios (0 o más); luego la palabra millones
    millones_raw = texto.str.extract(r"([\d,]+)\s*millones")[0]
    millones = (
        pd.to_numeric(millones_raw.str.replace(",", ".", regex=False), errors="coerce")
        * 1_000_000
    ).round(0)  # round evita decimales raros como 1100000.0000000002

    # fillna: se queda con el primer camino que funcionó en cada celda
    return ya_numero.fillna(pesos).fillna(millones)


def limpiar_experiencia(serie: pd.Series) -> pd.Series:
    """'3 años' -> 3, 7 -> 7. Lo que no tiene número queda NaN."""
    # (\d+) = primer grupo de dígitos seguidos; 5.0 -> '5.0' -> toma '5'
    digitos = serie.astype(str).str.extract(r"(\d+)")[0]
    return pd.to_numeric(digitos, errors="coerce")