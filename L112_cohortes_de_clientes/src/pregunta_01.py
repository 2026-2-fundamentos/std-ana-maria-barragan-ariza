import pandas as pd
import pathlib
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def build_cohort_analysis() -> pd.DataFrame:
    """
    Una tienda quiere saber si sus clientes vuelven a comprar después de su
    primera compra. Para responder, agrupe a los clientes en cohortes según
    el mes de su primera compra y mida, mes a mes, qué proporción de cada
    cohorte vuelve a comprar. Use `data/sales.csv.gz`, que tiene una fila por
    orden con su cliente (`CustomerID`) y su fecha (`OrderDate`).

    Use estas definiciones:

    - `cohort_month`: el mes de la primera compra del cliente, escrito como
      `AAAA-MM`.
    - `period_index`: los meses transcurridos desde `cohort_month`; es 0 en el
      mes de la primera compra, 1 en el mes siguiente, y así sucesivamente.
    - `active_customers`: la cantidad de clientes distintos de la cohorte que
      compraron en ese período.
    - `cohort_size`: la cantidad de clientes de la cohorte, es decir, sus
      clientes activos en el período 0.
    - `retention_rate`: `active_customers` sobre `cohort_size`.

    Genere dos archivos en `submission/`:

    1. `cohort_retention.csv`, sin el índice de Pandas, con las columnas
       `cohort_month`, `period_index`, `active_customers`, `cohort_size` y
       `retention_rate`, y una fila por cada combinación cohorte–período
       observada, ordenadas por cohorte y período.

    2. `cohort_retention_heatmap.png`, un mapa de calor de `retention_rate`
       con una fila por cohorte (eje vertical) y una columna por período
       (eje horizontal). Muestre los valores como porcentajes. Los períodos
       que todavía no se pueden observar para una cohorte no significan
       retención cero: déjelos vacíos en el mapa.

    La función también debe retornar la tabla de retención.

    Ejemplo del formato de `cohort_retention.csv`:

        cohort_month,period_index,active_customers,cohort_size,retention_rate
        2022-01,0,100,100,1.0
        2022-01,1,26,100,0.26
        ...
    """

    BASE_PATH = pathlib.Path(__file__).resolve().parent.parent
    OUT_PATH = BASE_PATH / "submission"
    OUT_PATH.mkdir(exist_ok=True)

    df = pd.read_csv(BASE_PATH / "data" / "sales.csv.gz", parse_dates=["OrderDate"])

    df["order_month"] = df["OrderDate"].dt.to_period("M")
    df["cohort"] = df.groupby("CustomerID")["order_month"].transform("min")

    df["period_index"] = (df["order_month"].dt.year - df["cohort"].dt.year) * 12 + (
        df["order_month"].dt.month - df["cohort"].dt.month
    )
    df["cohort_month"] = df["cohort"].astype(str)

    retention_table = (
        df.groupby(["cohort_month", "period_index"])["CustomerID"]
        .nunique()
        .reset_index(name="active_customers")
    )

    retention_table["cohort_size"] = retention_table.groupby("cohort_month")[
        "active_customers"
    ].transform("first")
    retention_table["retention_rate"] = (
        retention_table["active_customers"] / retention_table["cohort_size"]
    )
    retention_table.to_csv(OUT_PATH / "cohort_retention.csv", index=False)

    matrix = retention_table.pivot(
        index="cohort_month", columns="period_index", values="retention_rate"
    )
    fig, ax = plt.subplots(figsize=(10, 6))
    image = ax.imshow(matrix, cmap="Blues", vmin=0, vmax=1)
    ax.set_xticks(range(len(matrix.columns)), labels=matrix.columns)
    ax.set_yticks(range(len(matrix.index)), labels=matrix.index)
    ax.set_xlabel("Meses desde la primera compra")
    ax.set_ylabel("Cohorte")
    ax.set_title("Retención de clientes por cohorte")

    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            value = matrix.iat[i, j]
            if pd.notna(value):
                color = "white" if value > 0.5 else "black"
                ax.text(j, i, f"{value:.0%}", ha="center", va="center", color=color)

    fig.colorbar(image, ax=ax)
    fig.tight_layout()
    fig.savefig(OUT_PATH / "cohort_retention_heatmap.png", dpi=150)
    plt.close(fig)

    return retention_table
