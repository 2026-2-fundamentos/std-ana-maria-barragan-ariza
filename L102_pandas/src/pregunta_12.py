import pandas as pd
import os
import pathlib

def pregunta_12():
    """
    En `data/tbl2.tsv`, cada valor de la columna `c0` aparece en varias
    filas. Construya un DataFrame con una fila por cada valor de `c0`, en
    orden ascendente, y las columnas `c0` y `c5`. En `c5`, forme un texto
    `c5a:c5b` para cada fila de ese `c0`, ordene esos textos alfabéticamente y
    únalos separados por comas.

    Ejemplo del formato de la respuesta:

            c0                             c5
        0    0  bbb:0,ddd:9,ggg:8,hhh:2,jjj:3
        1    1        aaa:3,ccc:2,ddd:0,hhh:9
        2    2        ccc:6,ddd:2,ggg:5,jjj:1
        ...
    """
    BASE_DIR = pathlib.Path(__file__).resolve().parent.parent
    data_path = os.path.join(BASE_DIR, "data", "tbl2.tsv")
    df = pd.read_csv(data_path, sep="\t")

    result = (
        df.groupby("c0")
        .apply(lambda x: ",".join(sorted(f"{row['c5a']}:{row['c5b']}" for _, row in x.iterrows())))
        .reset_index(name="c5")
    )

    return result
