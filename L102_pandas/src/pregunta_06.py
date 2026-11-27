import pathlib
import pandas as pd

def pregunta_06():
    """
    Usando `data/tbl1.tsv`, obtenga los valores distintos de la columna `c4`,
    conviértalos a mayúsculas y retórnelos como una lista ordenada
    alfabéticamente.

    Ejemplo del formato de la respuesta:

        ["A", "B", "C", "D", "E", "F", "G"]
    """
    BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
    df = pd.read_csv(
        BASE_DIR / "data" / "tbl1.tsv",
        sep="\t",
    )
    return sorted(df["c4"].str.upper().unique().tolist())

