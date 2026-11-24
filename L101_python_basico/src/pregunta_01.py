import pathlib
import pandas as pd


def pregunta_01():
  BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
  df = pd.read_csv(
      BASE_DIR / "data" / "data.csv.gz",
      sep="\t",
      header=None,
      compression="gzip",
  )

  return int(df[1].sum())
