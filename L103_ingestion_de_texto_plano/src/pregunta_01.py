import pandas as pd
import re
import pathlib

def pregunta_01():
    """
    El archivo `data/clusters_report.txt` es un reporte de clústeres de
    palabras clave pensado para ser leído por una persona, no por un programa:
    los encabezados ocupan varias líneas, las columnas están alineadas con
    espacios y la lista de palabras clave de un clúster continúa en las líneas
    siguientes.

    Su tarea es convertir ese reporte en un DataFrame de Pandas con una fila
    por clúster y las columnas:

    - `cluster`: número del clúster, como entero.
    - `cantidad_de_palabras_clave`: como entero.
    - `porcentaje_de_palabras_clave`: como número decimal; por ejemplo, el
      texto `15,9 %` debe quedar como `15.9`.
    - `principales_palabras_clave`: todas las palabras clave del clúster en un
      solo texto, separadas por una coma y un único espacio.

    Retorne el DataFrame.

    Ejemplo del formato de la respuesta (se omite la última columna):

           cluster  cantidad_de_palabras_clave  porcentaje_de_palabras_clave
        0        1                         105                          15.9
        1        2                         102                          15.4
        ...
    """
    base_dir = pathlib.Path(__file__).resolve().parent.parent
    archivo = base_dir / "data" / "clusters_report.txt"

    patron = re.compile(r"^\s*(\d+)\s+(\d+)\s+([\d,]+)\s+%\s+(.*)$")
    registros = []
    actual = None

    for linea in archivo.read_text(encoding="utf-8").splitlines():
        coincidencia = patron.match(linea)

        if coincidencia:
            if actual is not None:
                registros.append(actual)

            cluster, cantidad, porcentaje, palabras = coincidencia.groups()
            actual = {
                "cluster": int(cluster),
                "cantidad_de_palabras_clave": int(cantidad),
                "porcentaje_de_palabras_clave": float(porcentaje.replace(",", ".")),
                "lineas_palabras": [palabras.strip()],
            }
        elif (
            actual is not None
            and linea.strip()
            and not re.fullmatch(r"-+", linea.strip())
        ):
            actual["lineas_palabras"].append(linea.strip())

    if actual is not None:
        registros.append(actual)

    filas = []
    for registro in registros:
        palabras = " ".join(registro.pop("lineas_palabras"))
        palabras = re.sub(r"\s+", " ", palabras).strip()
        palabras = re.sub(r"\s*,\s*", ", ", palabras).rstrip(". ")

        filas.append({
            **registro,
            "principales_palabras_clave": palabras,
        })

    return pd.DataFrame(filas, columns=[
        "cluster",
        "cantidad_de_palabras_clave",
        "porcentaje_de_palabras_clave",
        "principales_palabras_clave",
    ])