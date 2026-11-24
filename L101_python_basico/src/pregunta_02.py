import pathlib
import pandas as pd


def pregunta_02():
  """
    Cuente cuántos registros hay para cada letra de la primera columna
    (`letter`). Retorne una lista de tuplas `(letra, cantidad)` ordenada
    alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 8), ("B", 7), ("C", 5), ...]
    """
  BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
  df = pd.read_csv(
      BASE_DIR / "data" / "data.csv.gz",
      sep="\t",
      header=None,
      names=["letter", "value", "date", "letters", "dict"],
      compression="gzip",
  )
  counts = df["letter"].value_counts().sort_index()
  return [(letter, int(count)) for letter, count in counts.items()]
