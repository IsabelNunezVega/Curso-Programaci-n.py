"""PROYECTO · PARTE 4 — app.py: menú de consola para análisis de combustibles.

Proporciona una interfaz interactiva por terminal (opciones 0–8) sobre los
datos consolidados en `datos.py` y `analisis.py`, e integra `graficos.py` para
generar visualizaciones en PNG a partir de valores numéricos sin alterar.

Incluye:
- Resumen general (180 registros, ingresos totales y promedio, litros).
- Consultas de periodos, años de mayor ingreso y pregunta de negocio.
- Exportación de gráficos manteniendo coherencia con `dashboard.py`."""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

import analisis
import datos

CARPETA = Path(__file__).parent

def _fmt_colones(valor, decimales: int = 2) -> str:
    """Convierte a formato de colones las cantidades para que lean #.###,##."""
    if valor is None or pd.isna(valor):
        return "₡0,00;"
    s = f"{float(valor):,.{decimales}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"₡{s};"


def _fmt_litros(valor, decimales: int = 0) -> str:
    """Incorpra puntos de miles para que los litros sean más sencillos de leer."""
    if valor is None or pd.isna(valor):
        return "0"
    s = f"{float(valor):,.{decimales}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s if decimales == 0 else s


def _tabla_texto(df: pd.DataFrame, decimales_litros: int = 0) -> pd.DataFrame:
    """Hace una copia de la tabla para presentarla en un formato liimpio."""
    if df is None or df.empty:
        return df.copy() if isinstance(df, pd.DataFrame) else pd.DataFrame()
    out = df.copy()
    if "INGRESOS_MILES_CRC" in out.columns:
        out["INGRESOS_MILES_CRC"] = out["INGRESOS_MILES_CRC"].apply(_fmt_colones)
    if "LITROS" in out.columns:
        out["LITROS"] = out["LITROS"].apply(lambda v: _fmt_litros(v, decimales_litros))
    return out

def mostrar_menu():
    """Genera en la pantalla las opciones que se pueden elegir."""    
    print("\n---- SISTEMA DE ANÁLISIS DE COMBUSTIBLES (2020-2024) ----")
    print("1 - Resumen general")
    print("2 - Ver un periodo (años)")
    print("3 - Registros con ingreso menor que un límite")
    print("4 - Mayor ingreso registrado")
    print("5 - Mi pregunta (combustible con mayor ingreso acumulado)")
    print("6 - Gráfico de tendencia (guarda grafico.png)")
    print("7 - Gráfico de un periodo (guarda grafico_periodo.png)")
    print("8 - Barras por combustible (guarda grafico_combustibles.png)")
    print("0 - Salir")


def pedir_periodo():
    """Pide año inicial y final. Devuelve (inicio, fin) o None si no son válidos."""
    try:
        inicio = int(input("Ingrese el año inicial (ej. 2020): "))
        fin = int(input("Ingrese el año final (ej. 2024): "))
    except ValueError:
        print("Por favor, ingrese números válidos para los años.")
        return None
    if inicio > fin:
        print("El año inicial no puede ser mayor que el final.")
        return None
    return inicio, fin


def pausar():
    if sys.stdin.isatty():
        input("\nPresione Enter para volver al menú...")


def _obtener_tabla_y_resumen():
    """Intenta usar funciones públicas de analisis.py; si no, arma la tabla desde datos."""
    tabla = None
    res = None

    for fn_name in ("preparar_tabla", "construir_tabla", "tabla_consolidada", "preparar_datos"):
        fn = getattr(analisis, fn_name, None)
        if callable(fn):
            try:
                salida = fn()
                if isinstance(salida, pd.DataFrame):
                    tabla = salida
                    break
            except TypeError:
                pass

    if tabla is None:
        dc, dl = datos.cargar_datos()
        dfc = analisis._colones_a_largo(dc)
        dfl = analisis._litros_a_largo(dl)
        dfc_grp = dfc.groupby(["ANIO", "MES", "PRODUCTO_LIMPIO"], as_index=False)["INGRESOS_MILES_CRC"].sum(min_count=1)
        dfl_grp = dfl.groupby(["ANIO", "MES", "PRODUCTO_LIMPIO"], as_index=False)["LITROS"].sum(min_count=1)
        tabla = pd.merge(dfc_grp, dfl_grp, on=["ANIO", "MES", "PRODUCTO_LIMPIO"], how="outer")

    if callable(getattr(analisis, "resumen", None)):
        try:
            res = analisis.resumen(tabla)
        except Exception:
            res = None

    if not isinstance(res, dict):
        res = {
            "registros": len(tabla),
            "total_ingresos_miles_crc": float(tabla["INGRESOS_MILES_CRC"].sum(skipna=True)),
            "total_litros": float(tabla["LITROS"].sum(skipna=True)) if "LITROS" in tabla.columns else 0.0,
            "promedio_ingresos_miles_crc": float(tabla["INGRESOS_MILES_CRC"].mean(skipna=True)),
        }

    return tabla, res


def _guardar_y_mostrar(fig_path: Path):
    """Guarla la imagen del grafico."""
    plt.tight_layout()
    plt.savefig(fig_path, dpi=150)
    print(f"Guardado en: {fig_path}")
    plt.show()
    plt.close("all")


def main():
    """Carga los datos una sola vez y mantiene el menú abierto hasta que se elige el 0."""
    try:
        df, res = _obtener_tabla_y_resumen()
    except Exception as exc:
        print(f"No se pudieron cargar los datos: {exc}")
        input("Presione Enter para salir...")
        return

    if df is None or df.empty:
        print("La tabla consolidada está vacía.")
        return

    while True:
        mostrar_menu()
        opcion = input("Elija una opción: ").strip()

        if opcion == "1":
            print("\n--- RESUMEN GENERAL ---")
            for clave, valor in res.items():
                if "litro" in clave.lower():
                    print(f"{clave}: {_fmt_litros(valor)}")
                elif "ingreso" in clave.lower() or "crc" in clave.lower():
                    print(f"{clave}: {_fmt_colones(valor)}")
                elif isinstance(valor, float):
                    print(f"{clave}: {valor:,.2f}")
                else:
                    print(f"{clave}: {valor:,}")
            pausar()

        elif opcion == "2":
            periodo = pedir_periodo()
            if periodo is None:
                continue
            inicio, fin = periodo
            sub = df[(df["ANIO"] >= inicio) & (df["ANIO"] <= fin)]
            if sub.empty:
                print("No hay datos en ese periodo.")
            else:
                print(_tabla_texto(sub.head(30)).to_string(index=False))
                print(f"Total filas en periodo: {len(sub)}")
            pausar()

        elif opcion == "3":
            try:
                limite = float(input("Ingrese el límite de ingresos (miles CRC): "))
            except ValueError:
                print("Por favor, ingrese un número válido.")
                continue
            sub = df[df["INGRESOS_MILES_CRC"] < limite]
            if sub.empty:
                print("Ningún registro tiene ingresos menores a ese límite.")
            else:
                print(_tabla_texto(sub).to_string(index=False))
            pausar()

        elif opcion == "4":
            idx = df["INGRESOS_MILES_CRC"].idxmax()
            fila = df.loc[idx]
            print(
                f"Mayor ingreso: {int(fila['ANIO'])}-{int(fila['MES']):02d} | "
                f"{fila['PRODUCTO_LIMPIO']} | {_fmt_colones(fila['INGRESOS_MILES_CRC'])} miles CRC"
            )
            pausar()

        elif opcion == "5":
            pregunta = "Combustible con mayor ingreso acumulado en miles de colones en el periodo."
            grp = (
                df.groupby("PRODUCTO_LIMPIO", as_index=False)["INGRESOS_MILES_CRC"]
                .sum(min_count=1)
                .sort_values("INGRESOS_MILES_CRC", ascending=False)
            )
            lider = grp.iloc[0]
            print("\n" + "=" * 60)
            print("Pregunta:", pregunta)
            print(f"Respuesta: {lider['PRODUCTO_LIMPIO']} ({_fmt_colones(lider['INGRESOS_MILES_CRC'])} miles CRC)")
            print("=" * 60)
            pausar()

        elif opcion == "6":
            serie = df.groupby("ANIO")["INGRESOS_MILES_CRC"].sum(min_count=1)
            plt.figure(figsize=(8, 4))
            serie.plot(kind="line", marker="o", title="Tendencia anual de ingresos (miles CRC)")
            plt.xlabel("Año")
            plt.ylabel("Miles CRC")
            _guardar_y_mostrar(CARPETA / "grafico.png")

        elif opcion == "7":
            periodo = pedir_periodo()
            if periodo is None:
                continue
            inicio, fin = periodo
            sub = df[(df["ANIO"] >= inicio) & (df["ANIO"] <= fin)]
            if sub.empty:
                print("No hay datos en ese periodo.")
                continue
            piv = sub.pivot_table(
                index="ANIO",
                columns="PRODUCTO_LIMPIO",
                values="INGRESOS_MILES_CRC",
                aggfunc="sum",
            )
            plt.figure(figsize=(8, 4))
            piv.plot(kind="line", marker="o", ax=plt.gca())
            plt.title(f"Ingresos por combustible ({inicio}-{fin})")
            plt.xlabel("Año")
            plt.ylabel("Miles CRC")
            _guardar_y_mostrar(CARPETA / "grafico_periodo.png")

        elif opcion == "8":
            grp = df.groupby("PRODUCTO_LIMPIO")["INGRESOS_MILES_CRC"].sum(min_count=1)
            plt.figure(figsize=(7, 4))
            grp.plot(kind="bar", title="Ingreso acumulado por combustible (miles CRC)")
            plt.xlabel("Combustible")
            plt.ylabel("Miles CRC")
            _guardar_y_mostrar(CARPETA / "grafico_combustibles.png")

        elif opcion == "0":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida. Elija del 0 al 8.")

if __name__ == "__main__":
    main()
