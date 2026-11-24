import pathlib
import pandas as pd


def pregunta_09():
  """
    Cuente cuántas veces aparece cada clave en la quinta columna (`metrics`)
    de todo el archivo. Retorne un diccionario `{clave: cantidad}` con las
    claves en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"aaa": 13, "bbb": 16, "ccc": 23, ...}
    """
  BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
  df = pd.read_csv(
      BASE_DIR / "data" / "data.csv.gz",
      sep="\t",
      header=None,
      names=["letter", "value", "date", "letters", "metrics"],
      compression="gzip",
  )

  conteo = {}
  for fila in df["metrics"]:
    for par in fila.split(","):
      clave, _ = par.split(":")
      conteo[clave] = conteo.get(clave, 0) + 1

  return {clave: conteo[clave] for clave in sorted(conteo)}
