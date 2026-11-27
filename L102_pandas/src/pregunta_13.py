import pandas as pd
import os
import pathlib

def pregunta_13():
    """
    Combine las tablas `data/tbl0.tsv` y `data/tbl2.tsv` usando la columna
    `c0`, que ambas comparten. Luego, sume los valores de la columna `c5b`
    para cada categoría de la columna `c1`. Retorne una Serie de Pandas cuyo
    índice son las categorías, en orden alfabético, y cuyos valores son las
    sumas.

    Ejemplo del formato de la respuesta:

        c1
        A    146
        B    134
        C     81
        ...
    """
    BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
    data_path_tbl0 = os.path.join(BASE_DIR, "data", "tbl0.tsv")
    data_path_tbl2 = os.path.join(BASE_DIR, "data", "tbl2.tsv")

    df_tbl0 = pd.read_csv(data_path_tbl0, sep="\t")
    df_tbl2 = pd.read_csv(data_path_tbl2, sep="\t")

    merged_df = pd.merge(df_tbl0, df_tbl2, on="c0")
    result = merged_df.groupby("c1")["c5b"].sum().sort_index()

    return result
