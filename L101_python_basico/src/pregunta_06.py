import pathlib
import pandas as pd


def pregunta_06():
  """
    La quinta columna (`metrics`) contiene pares `clave:valor` separados por
    comas. Para cada clave, encuentre el valor mínimo y el valor máximo que
    aparecen en todo el archivo. Retorne una lista de tuplas
    `(clave, mínimo, máximo)` ordenada alfabéticamente por la clave.

    Observe que el orden es mínimo y luego máximo, al contrario de la
    pregunta 5.

    Ejemplo del formato de la respuesta:

        [("aaa", 1, 9), ("bbb", 1, 9), ...]
    """
  BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
  df = pd.read_csv(
      BASE_DIR / "data" / "data.csv.gz",
      sep="\t",
      header=None,
      names=["letter", "value", "date", "letters", "metrics"],
      compression="gzip",
  )

  valores_por_clave = {}
  for fila in df["metrics"]:
    for par in fila.split(","):
      clave, valor = par.split(":")
      valores_por_clave.setdefault(clave, []).append(int(valor))

  return [
      (clave, min(valores), max(valores))
      for clave, valores in sorted(valores_por_clave.items())
  ]
