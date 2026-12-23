"""PROYECTO · PARTE 2 (GUIADA) — analisis.py: funciones de análisis y consolidación
Este archivo no conversa con la persona (sin input). Recibe la tabla o las fuentes
de datos.py, normaliza los nombres de combustibles y calcula los indicadores:

  - filtrar_periodo(datos, inicio, fin)
  - periodos_ingreso_menor(datos, limite)
  - resumen(datos)
  - anio_mayor(datos, columna)
  - mi_pregunta(datos)"""


import pandas as pd
from datos import cargar_datos

COLS_COLONES = ["ANIO", "MES", "PRODUCTO_LIMPIO", "INGRESOS_MILES_CRC"]
COLS_LITROS = ["ANIO", "MES", "PRODUCTO_LIMPIO", "LITROS"]

MESES_MAP = {
    "ENE": 1, "FEB": 2, "MAR": 3, "ABR": 4, "MAY": 5, "JUN": 6,
    "JUL": 7, "AGO": 8, "SET": 9, "SEP": 9, "OCT": 10, "NOV": 11, "DIC": 12,
}

MAPA_PRODUCTOS = {
    "GASOLINA SUPER ( SUPERIOR )": "SUPER",
    "GASOLINA SUPER": "SUPER",
    "SUPER": "SUPER",
    "GASOLINA PLUS 91 ( REGULAR )": "REGULAR",
    "GASOLINA REGULAR": "REGULAR",
    "REGULAR": "REGULAR",
    "DIESEL 50": "DIESEL 50",
    "DIESEL50": "DIESEL 50",
}


def filtrar_periodo(datos: pd.DataFrame, inicio: int, fin: int) -> pd.DataFrame:
    """Devuelve las filas cuyo ANIO esté entre inicio y fin, ambos incluidos."""
    if datos.empty or "ANIO" not in datos.columns:
        return datos.copy()
    copia = datos.copy()
    anios = pd.to_numeric(copia["ANIO"], errors="coerce")
    mask = (anios >= inicio) & (anios <= fin)
    return copia.loc[mask].copy()


def periodos_ingreso_menor(datos: pd.DataFrame, limite: float) -> pd.DataFrame:
    """Devuelve ANIO, MES, PRODUCTO_LIMPIO e INGRESOS_MILES_CRC menores que limite."""
    columna = "INGRESOS_MILES_CRC"
    candidatas = ["ANIO", "MES", "PRODUCTO_LIMPIO", columna]
    cols = [c for c in candidatas if c in datos.columns]
    if datos.empty or columna not in datos.columns:
        return pd.DataFrame(columns=cols)
    mask = pd.to_numeric(datos[columna], errors="coerce") < limite
    return datos.loc[mask, cols].copy()


def resumen(datos: pd.DataFrame) -> dict:
    """Devuelve un resumen numérico del período sin mezclar unidades."""
    ingresos = (
        pd.to_numeric(datos["INGRESOS_MILES_CRC"], errors="coerce")
        if "INGRESOS_MILES_CRC" in datos.columns
        else pd.Series(dtype="float64")
    )
    litros = (
        pd.to_numeric(datos["LITROS"], errors="coerce")
        if "LITROS" in datos.columns
        else pd.Series(dtype="float64")
    )
    return {
        "registros": int(len(datos)),
        "total_ingresos_miles_crc": float(ingresos.sum(skipna=True)) if not ingresos.empty else 0.0,
        "total_litros": float(litros.sum(skipna=True)) if not litros.empty else 0.0,
        "promedio_ingresos_miles_crc": float(ingresos.mean(skipna=True)) if not ingresos.empty else float("nan"),
    }


def anio_mayor(datos: pd.DataFrame, columna: str):
    """Devuelve (anio, valor) de la fila con el valor más alto en columna."""
    if datos.empty or columna not in datos.columns or "ANIO" not in datos.columns:
        return None
    serie = pd.to_numeric(datos[columna], errors="coerce").dropna()
    if serie.empty:
        return None
    idx = serie.idxmax()
    anio_val = pd.to_numeric(datos.loc[idx, "ANIO"], errors="coerce")
    if pd.isna(anio_val):
        return None
    return int(anio_val), int(round(float(serie.loc[idx])))


def mi_pregunta(datos: pd.DataFrame) -> dict:
    """Combustible con mayor ingreso acumulado en miles de colones en el periodo."""
    if datos.empty or "PRODUCTO_LIMPIO" not in datos.columns or "INGRESOS_MILES_CRC" not in datos.columns:
        return {"producto": None, "total_miles_crc": 0.0}
    tmp = datos.copy()
    tmp["INGRESOS_MILES_CRC"] = pd.to_numeric(tmp["INGRESOS_MILES_CRC"], errors="coerce")
    agrupado = (
        tmp.groupby("PRODUCTO_LIMPIO", dropna=True)["INGRESOS_MILES_CRC"]
        .sum()
        .sort_values(ascending=False)
    )
    if agrupado.empty:
        return {"producto": None, "total_miles_crc": 0.0}
    return {
        "producto": str(agrupado.index[0]),
        "total_miles_crc": float(agrupado.iloc[0]),
    }


def _normalizar_producto(serie: pd.Series) -> pd.Series:
    limpia = (
        serie.astype(str)
        .str.strip()
        .str.upper()
        .str.replace("Ú", "U", regex=False)
        .str.replace("É", "E", regex=False)
        .str.replace("Í", "I", regex=False)
        .str.replace("Ó", "O", regex=False)
        .str.replace("Á", "A", regex=False)
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )
    return limpia.replace(MAPA_PRODUCTOS)


def _iter_fuente(fuente):
    if isinstance(fuente, dict):
        return list(fuente.items())
    if isinstance(fuente, (list, tuple)):
        return [(None, item) for item in fuente]
    return [(None, fuente)]


def _colones_a_largo(fuente) -> pd.DataFrame:
    frames = []
    for clave, df in _iter_fuente(fuente):
        if not isinstance(df, pd.DataFrame) or df.empty:
            continue
        tmp = df.copy()
        producto_col = "PRODUCTO_LIMPIO" if "PRODUCTO_LIMPIO" in tmp.columns else "PRODUCTO"
        if producto_col not in tmp.columns:
            continue
        id_vars = [c for c in (producto_col, "ANIO") if c in tmp.columns]
        mes_cols = [c for c in tmp.columns if str(c).strip().upper() in MESES_MAP]
        if not mes_cols:
            continue
        largo = tmp.melt(
            id_vars=id_vars,
            value_vars=mes_cols,
            var_name="MES_TXT",
            value_name="INGRESOS_MILES_CRC",
        )
        largo["MES"] = largo["MES_TXT"].astype(str).str.strip().str.upper().map(MESES_MAP)
        if "ANIO" not in largo.columns:
            largo["ANIO"] = int(clave) if str(clave).isdigit() else pd.NA
        largo["PRODUCTO_LIMPIO"] = _normalizar_producto(largo[producto_col])
        valores_colones = (
            largo["INGRESOS_MILES_CRC"]
            .astype(str)
            .str.replace("\u00a0", "", regex=False)  # espacio duro de Excel
            .str.replace(" ", "", regex=False)
            .str.replace(",", ".", regex=False)      # solo si usan coma decimal
            .str.strip()
        )
        largo["INGRESOS_MILES_CRC"] = pd.to_numeric(valores_colones, errors="coerce")
        largo = largo.dropna(subset=["ANIO", "MES"])
        largo["ANIO"] = pd.to_numeric(largo["ANIO"], errors="coerce").astype("Int64")
        largo["MES"] = largo["MES"].astype(int)
        frames.append(largo[COLS_COLONES])
    if not frames:
        return pd.DataFrame(columns=COLS_COLONES)
    return pd.concat(frames, ignore_index=True)[COLS_COLONES]


def _litros_a_largo(fuente) -> pd.DataFrame:
    frames = []
    for _, df in _iter_fuente(fuente):
        if not isinstance(df, pd.DataFrame) or df.empty:
            continue
        tmp = df.copy()
        tmp.columns = [
            c.strftime("%Y-%m-%d") if hasattr(c, "strftime") else str(c).strip()
            for c in tmp.columns
        ]
        producto_col = "PRODUCTO_LIMPIO" if "PRODUCTO_LIMPIO" in tmp.columns else "PRODUCTO"
        if producto_col not in tmp.columns:
            continue

        ignorar = {
            producto_col, "PRODUCTO", "PRODUCTO_LIMPIO", "ANIO",
            "TERMINALES", "TOTAL LITROS", "ACUMULADO",
        }
        val_cols = [c for c in tmp.columns if c not in ignorar]
        if not val_cols:
            continue

        tiene_anio = "ANIO" in tmp.columns
        id_vars = [producto_col] + (["ANIO"] if tiene_anio else [])

        largo = tmp.melt(
            id_vars=id_vars,
            value_vars=val_cols,
            var_name="PERIODO",
            value_name="LITROS",
        )

        largo["PRODUCTO_LIMPIO"] = _normalizar_producto(largo[producto_col])

        valores_litros = (
            largo["LITROS"]
            .astype(str)
            .str.replace(r"[\s\u00a0\u202f]+", "", regex=True)
            .str.replace(",", ".", regex=False)
            .str.strip()
        )
        largo["LITROS"] = pd.to_numeric(valores_litros, errors="coerce")

        periodo_str = largo["PERIODO"].astype(str).str.strip()
        fechas = pd.to_datetime(periodo_str, format="%Y-%m-%d", errors="coerce")

        partes = periodo_str.str.upper().str.split()
        mes_txt = partes.str[0].map(MESES_MAP)
        anio_txt = pd.to_numeric(partes.str[1], errors="coerce")

        anio_calc = fechas.dt.year.fillna(anio_txt)
        if tiene_anio:
            anio_fallback = pd.to_numeric(largo["ANIO"], errors="coerce")
            anio_calc = anio_calc.fillna(anio_fallback)

        largo["ANIO"] = anio_calc
        largo["MES"] = fechas.dt.month.fillna(mes_txt)

        largo = largo.dropna(subset=["ANIO", "MES"])
        largo["ANIO"] = pd.to_numeric(largo["ANIO"], errors="coerce").astype("Int64")
        largo["MES"] = largo["MES"].astype(int)
        frames.append(largo[COLS_LITROS])

    if not frames:
        return pd.DataFrame(columns=COLS_LITROS)
    return pd.concat(frames, ignore_index=True)[COLS_LITROS]


def consolidar_datos(datos_colones=None, datos_litros=None) -> pd.DataFrame:
    """Consolida ingresos (miles CRC) y litros en una tabla mensual por combustible."""
    if datos_colones is None or datos_litros is None:
        datos_colones, datos_litros = cargar_datos()
    if datos_colones is None or datos_litros is None:
        return pd.DataFrame(columns=["ANIO", "MES", "PRODUCTO_LIMPIO", "INGRESOS_MILES_CRC", "LITROS"])

    df_colones = _colones_a_largo(datos_colones)
    df_litros = _litros_a_largo(datos_litros)
    if df_colones.empty and df_litros.empty:
        return pd.DataFrame(columns=["ANIO", "MES", "PRODUCTO_LIMPIO", "INGRESOS_MILES_CRC", "LITROS"])

    claves = ["ANIO", "MES", "PRODUCTO_LIMPIO"]

    if not df_colones.empty:
        df_colones = (
            df_colones.groupby(claves, as_index=False, dropna=False)["INGRESOS_MILES_CRC"]
            .sum(min_count=1)
        )

    if not df_litros.empty:
        df_litros = (
            df_litros.groupby(claves, as_index=False, dropna=False)["LITROS"]
            .sum(min_count=1)
        )

    if df_colones.empty:
        tabla = df_litros.copy()
        tabla["INGRESOS_MILES_CRC"] = pd.NA
    elif df_litros.empty:
        tabla = df_colones.copy()
        tabla["LITROS"] = pd.NA
    else:
        tabla = pd.merge(df_colones, df_litros, on=claves, how="outer")

    tabla["PRODUCTO_LIMPIO"] = _normalizar_producto(tabla["PRODUCTO_LIMPIO"])
    productos_objetivo = {"SUPER", "REGULAR", "DIESEL 50"}
    filtrados = tabla[tabla["PRODUCTO_LIMPIO"].isin(productos_objetivo)]
    return filtrados if not filtrados.empty else tabla


if __name__ == "__main__":

    def _fmt_colones(valor, decimales: int = 2) -> str:
        if valor is None or pd.isna(valor):
            return "₡0,00;"
        s = f"{float(valor):,.{decimales}f}".replace(",", "X").replace(".", ",").replace("X", ".")
        return f"₡{s};"

    def _fmt_litros(valor, decimales: int = 0) -> str:
        if valor is None or pd.isna(valor):
            return "0"
        s = f"{float(valor):,.{decimales}f}".replace(",", "X").replace(".", ",").replace("X", ".")
        return s

    def _tabla_texto(df: pd.DataFrame, decimales_litros: int = 0) -> pd.DataFrame:
        if df is None or df.empty:
            return df.copy() if isinstance(df, pd.DataFrame) else pd.DataFrame()
        out = df.copy()
        if "INGRESOS_MILES_CRC" in out.columns:
            out["INGRESOS_MILES_CRC"] = out["INGRESOS_MILES_CRC"].apply(_fmt_colones)
        if "LITROS" in out.columns:
            out["LITROS"] = out["LITROS"].apply(lambda v: _fmt_litros(v, decimales_litros))
        return out

    tabla = consolidar_datos()

    print("Ingreso menor:")
    print(_tabla_texto(periodos_ingreso_menor(tabla, 100_000).head(5)).to_string(index=False))

    res = resumen(tabla)
    print(
        "Resumen:",
        {
            "registros": res["registros"],
            "total_ingresos_miles_crc": _fmt_colones(res["total_ingresos_miles_crc"]),
            "total_litros": _fmt_litros(res["total_litros"]),
            "promedio_ingresos_miles_crc": _fmt_colones(res["promedio_ingresos_miles_crc"]),
        },
    )

    mayor = anio_mayor(tabla, "INGRESOS_MILES_CRC")
    if mayor:
        print("Mayor ingreso:", (mayor[0], _fmt_colones(mayor[1])))

    preg = mi_pregunta(tabla)
    print(
        "Mi pregunta:",
        {
            "producto": preg["producto"],
            "total_miles_crc": _fmt_colones(preg["total_miles_crc"]),
        },
    )