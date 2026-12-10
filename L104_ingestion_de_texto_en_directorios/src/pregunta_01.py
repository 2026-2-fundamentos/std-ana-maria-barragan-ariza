import pathlib
import pandas as pd

def pregunta_01():
    """
    Las frases de este laboratorio no están en una tabla, sino en miles de
    archivos de texto organizados en carpetas. Dentro de `data/` hay dos
    carpetas, `train/` y `test/`, y cada una contiene las carpetas
    `negative/`, `neutral/` y `positive/`. Cada archivo `.txt` contiene una
    frase, y la carpeta donde se encuentra indica su sentimiento.

    Su tarea es construir un dataset para cada división y guardarlo en:

    - `submission/train_dataset.csv`
    - `submission/test_dataset.csv`

    Cada archivo debe tener dos columnas: `phrase`, con el texto de la frase,
    y `target`, con el nombre de la carpeta de sentimiento (`negative`,
    `neutral` o `positive`). Recorra las carpetas y los archivos en orden
    alfabético, de modo que el resultado sea siempre el mismo. No guarde el
    índice de Pandas en el CSV.

    Ejemplo del formato de cada archivo:

        phrase,target
        "The real estate company posted a net loss ...",negative
        ...
        "Cardona slowed her vehicle , turned around ...",neutral
        ...
    """
    BASE_PATH = pathlib.Path(__file__).parent.parent
    OUT_PATH = BASE_PATH / "submission"

    for document in ["train", "test"]:
        registers = []
        for sentiment in ["negative", "neutral", "positive"]:
            folder_path = BASE_PATH / "data" / document / sentiment
            for file_path in sorted(folder_path.glob("*.txt")):
                with open(file_path, "r", encoding="utf-8") as f:
                    phrase = f.read().strip()
                    registers.append({"phrase": phrase, "target": sentiment})

        df = pd.DataFrame(registers)
        df.to_csv(OUT_PATH / f"{document}_dataset.csv", index=False)
