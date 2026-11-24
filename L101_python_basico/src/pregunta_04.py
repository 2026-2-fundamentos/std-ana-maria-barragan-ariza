import pathlib
import pandas as pd


def pregunta_04():
  """
    Cuente cuántos registros hay en cada mes, usando la fecha de la tercera
    columna (`date`). Represente el mes como un texto de dos dígitos y retorne
    una lista de tuplas `(mes, cantidad)` ordenada por el mes.

    Ejemplo del formato de la respuesta:

        [("01", 3), ("02", 4), ("03", 2), ...]
    """
  BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
  df = pd.read_csv(
      BASE_DIR / "data" / "data.csv.gz",
      sep="\t",
      header=None,
      names=["letter", "value", "date", "letters", "dict"],
      compression="gzip",
  )
  months = df["date"].str.split("-").str[1]
  counts = months.value_counts().sort_index()
  return [(month, int(count)) for month, count in counts.items()]
