import pathlib
import pandas as pd


def pregunta_03():
  """
    Sume los valores de la segunda columna (`value`) para cada letra de la
    primera columna (`letter`). Retorne una lista de tuplas `(letra, suma)`
    ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 53), ("B", 36), ("C", 27), ...]
    """
  BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
  df = pd.read_csv(
      BASE_DIR / "data" / "data.csv.gz",
      sep="\t",
      header=None,
      names=["letter", "value", "date", "letters", "dict"],
      compression="gzip",
  )
  sums = df.groupby("letter")["value"].sum().sort_index()
  return [(letter, int(total)) for letter, total in sums.items()]
