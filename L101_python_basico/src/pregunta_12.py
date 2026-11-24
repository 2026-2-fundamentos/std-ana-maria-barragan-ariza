import pathlib
import pandas as pd


def pregunta_12():
  """
    Para cada letra de la primera columna (`letter`), sume todos los valores
    numéricos de los pares `clave:valor` de la quinta columna (`metrics`).
    Retorne un diccionario `{letra: suma}` con las letras en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"A": 177, "B": 187, "C": 114, ...}
    """
  BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
  df = pd.read_csv(
      BASE_DIR / "data" / "data.csv.gz",
      sep="\t",
      header=None,
      names=["letter", "value", "date", "codes", "metrics"],
      compression="gzip",
  )

  sumas = {}
  for row in df.itertuples(index=False):
    total_fila = sum(int(par.split(":")[1]) for par in row.metrics.split(","))
    sumas[row.letter] = sumas.get(row.letter, 0) + total_fila

  return {letter: sumas[letter] for letter in sorted(sumas)}
