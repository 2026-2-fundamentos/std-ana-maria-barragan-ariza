

import pathlib
import pandas as pd

def pregunta_01():
    """
    ¿Cuántos registros tiene la tabla `data/tbl0.tsv`? Retorne la cantidad
    como un número entero.

    Ejemplo del formato de la respuesta:

        40
    """
    BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
    df = pd.read_csv(
        BASE_DIR / "data" / "tbl0.tsv",
        sep="\t",
    )
    return int(df.shape[0])
