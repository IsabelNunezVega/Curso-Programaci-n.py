"""Dashboard interactiva que permite ver las ventas de combustible dentro de los años 2020-2024."""


from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

import analisis
import datos
import graficos

st.set_page_config(
    page_title="Análisis de Combustibles (2020-2024)",
    layout="wide",
)

st.title("Sistema de Análisis de Combustibles (2020–2024)")
st.caption("Consolidación de ingresos (miles CRC) y litros · Costa Rica")


def _fmt_colones(valor, decimales: int = 2) -> str:
    if valor is None or pd.isna(valor):
        return "₡0,00;"
    s = f"{float(valor):,.{decimales}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"₡{s};"


def _fmt_litros(valor, decimales: int = 0) -> str:
    if valor is None or pd.isna(valor):
        return "0"
    return f"{float(valor):,.{decimales}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _tabla_texto(df: pd.DataFrame, decimales_litros: int = 0) -> pd.DataFrame:
    if df is None or df.empty:
        return df.copy() if isinstance(df, pd.DataFrame) else pd.DataFrame()
    out = df.copy()
    if "INGRESOS_MILES_CRC" in out.columns:
        out["INGRESOS_MILES_CRC"] = out["INGRESOS_MILES_CRC"].apply(_fmt_colones)
    if "LITROS" in out.columns:
        out["LITROS"] = out["LITROS"].apply(lambda v: _fmt_litros(v, decimales_litros))
    return out


@st.cache_data
def cargar_tabla() -> pd.DataFrame:
    ingresos, litros = datos.cargar_datos()
    return analisis.consolidar_datos(ingresos, litros)


df = cargar_tabla()
if df is None or df.empty:
    st.error("No se pudieron cargar o consolidar los datos.")
    st.stop()

# Filtros en barra lateral para explorar por año, combustible y métrica.
anios_validos = sorted(pd.to_numeric(df["ANIO"], errors="coerce").dropna().astype(int).unique().tolist())
min_anio, max_anio = min(anios_validos), max(anios_validos)

rango_anios = st.sidebar.slider(
    "Rango de años",
    min_value=min_anio,
    max_value=max_anio,
    value=(min_anio, max_anio),
)

productos = sorted(df["PRODUCTO_LIMPIO"].dropna().astype(str).unique().tolist())
productos_sel = st.sidebar.multiselect(
    "Combustibles",
    options=productos,
    default=productos,
)

metrica = st.sidebar.selectbox(
    "Métrica para gráficos",
    options=["INGRESOS_MILES_CRC", "LITROS"],
    format_func=lambda c: "Ingresos (miles CRC)" if c == "INGRESOS_MILES_CRC" else "Litros",
)

df_filtrado = analisis.filtrar_periodo(df, rango_anios[0], rango_anios[1])
if productos_sel:
    df_filtrado = df_filtrado[df_filtrado["PRODUCTO_LIMPIO"].isin(productos_sel)].copy()

if df_filtrado.empty:
    st.warning("No hay registros para los filtros seleccionados.")
    st.stop()

# KPIs
res = analisis.resumen(df_filtrado)
pregunta = analisis.mi_pregunta(df_filtrado)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Registros", f"{res['registros']:,}".replace(",", "."))
c2.metric("Ingresos (miles CRC)", _fmt_colones(res["total_ingresos_miles_crc"]))
c3.metric("Litros totales", _fmt_litros(res["total_litros"]))
c4.metric("Líder en ingresos", str(pregunta.get("producto") or "N/A"))

# Gráficos reutilizando graficos.py
tmp_dir = Path(".streamlit_cache_imgs")
tmp_dir.mkdir(exist_ok=True)

col_izq, col_der = st.columns(2)

with col_izq:
    st.subheader(f"Tendencia {rango_anios[0]}–{rango_anios[1]}")
    ruta_periodo = tmp_dir / "dash_periodo.png"
    ejes_p = graficos.graficar_periodo(
        df_filtrado,
        rango_anios[0],
        rango_anios[1],
        ruta_periodo,
        columna=metrica,
    )
    st.pyplot(ejes_p.figure, clear_figure=True)
    plt.close(ejes_p.figure)

with col_der:
    st.subheader("Acumulado por combustible")
    ruta_barras = tmp_dir / "dash_combustibles.png"
    ejes_b = graficos.graficar_combustibles(
        df_filtrado,
        ruta_barras,
        inicio=rango_anios[0],
        fin=rango_anios[1],
        columna=metrica,
    )
    st.pyplot(ejes_b.figure, clear_figure=True)
    plt.close(ejes_b.figure)

# Tabla final con el mismo formato de moneda y litros que tiene el resto del proyecto
st.subheader("Detalle de registros")
df_mostrar = _tabla_texto(df_filtrado)
st.dataframe(df_mostrar, width="stretch")