import pathlib
import pandas as pd


def pregunta_11():
  """
    La cuarta columna (`codes`) contiene letras minúsculas separadas por
    comas. Para cada una de esas letras, sume los valores de la segunda
    columna (`value`) de los registros en los que aparece. Retorne un
    diccionario `{letra: suma}` con las letras en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"a": 122, "b": 49, "c": 91, ...}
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
    valor = int(row.value)
    for code in row.codes.split(","):
      sumas[code] = sumas.get(code, 0) + valor

  return {code: sumas[code] for code in sorted(sumas)}
