"""PROYECTO · PARTE 3 — graficos.py: mostrar las respuestas (Combustibles 2020-2024)
Cada función RECIBE la tabla, DIBUJA, GUARDA la imagen en "archivo" y DEVUELVE los ejes
(lo que devuelve el método plot de la tabla).
Dentro de las funciones: no use input ni muestre la ventana; eso lo hace app.py.
"""

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

from analisis import filtrar_periodo


def _preparar_serie_mensual(df: pd.DataFrame, columna: str) -> pd.DataFrame:
    base = df.copy()
    base["PERIODO_FECHA"] = pd.to_datetime(
        base["ANIO"].astype(str) + "-" + base["MES"].astype(str).str.zfill(2) + "-01",
        errors="coerce",
    )
    base = base.dropna(subset=["PERIODO_FECHA"])
    return base.pivot_table(
        index="PERIODO_FECHA",
        columns="PRODUCTO_LIMPIO",
        values=columna,
        aggfunc="sum",
    ).sort_index()


def graficar_tendencia(datos: pd.DataFrame, archivo, columna: str = "INGRESOS_MILES_CRC"):
    """Grafica la tendencia mensual de ingresos (o litros) por combustible."""
    piv = _preparar_serie_mensual(datos, columna)
    ejes = piv.plot(
        kind="line",
        marker="o",
        linewidth=1.8,
        title="Tendencia mensual de combustibles (2020-2024)",
        xlabel="Periodo",
        ylabel="Miles CRC" if columna == "INGRESOS_MILES_CRC" else "Litros",
        figsize=(10, 6),
    )
    plt.tight_layout()
    plt.savefig(archivo)
    return ejes


def graficar_periodo(
    datos: pd.DataFrame,
    inicio: int,
    fin: int,
    archivo,
    columna: str = "INGRESOS_MILES_CRC",
):
    """Igual que graficar_tendencia, pero solo entre inicio y fin."""
    periodo = filtrar_periodo(datos, inicio, fin)
    piv = _preparar_serie_mensual(periodo, columna)
    ejes = piv.plot(
        kind="line",
        marker="o",
        linewidth=1.8,
        title=f"Tendencia de combustibles, {inicio}-{fin}",
        xlabel="Periodo",
        ylabel="Miles CRC" if columna == "INGRESOS_MILES_CRC" else "Litros",
        figsize=(10, 6),
    )
    plt.tight_layout()
    plt.savefig(archivo)
    return ejes


def graficar_combustibles(
    datos: pd.DataFrame,
    archivo,
    inicio: int | None = None,
    fin: int | None = None,
    columna: str = "INGRESOS_MILES_CRC",
):
    """Gráfico de barras acumulado por combustible. Sin leyenda."""
    base = datos
    titulo = "Acumulado por combustible (2020-2024)"
    if inicio is not None and fin is not None:
        base = filtrar_periodo(datos, inicio, fin)
        titulo = f"Acumulado por combustible, {inicio}-{fin}"

    resumen = (
        base.groupby("PRODUCTO_LIMPIO")[columna]
        .sum()
        .sort_values(ascending=False)
    )
    ejes = resumen.plot.bar(
        title=titulo,
        xlabel="Combustible",
        ylabel="Miles CRC" if columna == "INGRESOS_MILES_CRC" else "Litros",
        legend=False,
        figsize=(10, 6),
    )
    plt.tight_layout()
    plt.savefig(archivo)
    return ejes


def _obtener_tabla_consolidada(analisis_mod, ingresos, litros):
    for nombre in (
        "construir_dataframe",
        "preparar_datos",
        "consolidar_datos",
        "unir_datos",
    ):
        fn = getattr(analisis_mod, nombre, None)
        if callable(fn):
            return fn(ingresos, litros)
    if isinstance(ingresos, pd.DataFrame):
        return ingresos
    raise AttributeError(
        "No se encontró función de consolidación en analisis.py "
        "(construir_dataframe / preparar_datos / consolidar_datos)."
    )


if __name__ == "__main__":
    import datos
    import analisis

    ingresos, litros = datos.cargar_datos()
    df = _obtener_tabla_consolidada(analisis, ingresos, litros)
    if df is not None and not df.empty:
        carpeta = Path(__file__).parent
        graficar_tendencia(df, carpeta / "grafico.png")
        graficar_periodo(df, 2020, 2024, carpeta / "grafico_periodo.png")
        graficar_combustibles(df, carpeta / "grafico_combustibles.png")
        plt.show()
