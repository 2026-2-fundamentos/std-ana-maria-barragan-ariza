import pathlib
import pandas as pd


def pregunta_05():
  """
    Para cada letra de la primera columna (`letter`), encuentre el valor
    máximo y el valor mínimo de la segunda columna (`value`). Retorne una lista
    de tuplas `(letra, máximo, mínimo)` ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 9, 2), ("B", 9, 1), ...]
    """
  BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
  df = pd.read_csv(
      BASE_DIR / "data" / "data.csv.gz",
      sep="\t",
      header=None,
      names=["letter", "value", "date", "letters", "dict"],
      compression="gzip",
  )
  stats = df.groupby("letter")["value"].agg(["max", "min"]).sort_index()
  return [
      (letter, int(row["max"]), int(row["min"]))
      for letter, row in stats.iterrows()
  ]
