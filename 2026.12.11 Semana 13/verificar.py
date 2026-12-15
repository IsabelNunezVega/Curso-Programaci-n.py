"""Verificador de la Semana 13. Dice qué falta, pero no muestra la solución.

    python verificar.py              revisa todo el proyecto
    python verificar.py datos        revisa datos.py  (también: analisis, graficos, app)

Solo datos.py conoce el CSV: los demás archivos piden la tabla con preparar_datos().

Cada archivo se prueba con los datos reales y con OTROS datos distintos: los resultados deben
calcularse con código, no escribirse a mano. Los gráficos se revisan sin abrir ventanas.

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""
import builtins
import contextlib
import csv
import importlib
import io
import os
import shutil
import sys
import tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parent
CSV = "nacimientos_defunciones.csv"
CARPETA = "proyecto"
MODULOS = ("datos", "analisis", "graficos", "app")
sys.dont_write_bytecode = True


class Falla(Exception):
    pass


def leer(ruta):
    with open(ruta, encoding="utf-8-sig") as archivo:
        return [{k: int(v) for k, v in fila.items()} for fila in csv.DictReader(archivo)]


def otros_datos(filas):
    return [{"Año": f["Año"],
             "Nacimientos": f["Nacimientos"] + f["Año"] * 7919 % 9973 - 4000,
             "Defunciones": f["Defunciones"] + f["Año"] * 104729 % 4999 - 2000}
            for f in filas[2:-1]]    # cambian también la cantidad y los años


def numero(diccionario, clave, esperado):
    if clave not in diccionario:
        raise Falla(f"falta la clave {clave}")
    try:
        correcto = abs(float(diccionario[clave]) - esperado) < 0.01
    except (TypeError, ValueError):
        raise Falla(f"{clave} debe ser un número")
    if not correcto:
        raise Falla(f"{clave} no da el valor correcto")


def tabla(valor, nombre, filas, columnas=None):
    """Comprueba que la tabla tenga los años esperados y las columnas pedidas."""
    if not hasattr(valor, "columns"):
        raise Falla(f"{nombre} debe devolver una tabla (DataFrame)")
    if columnas and list(valor.columns) != columnas:
        raise Falla(f"{nombre} debe devolver solo las columnas {columnas}")
    if "Año" not in valor.columns:
        raise Falla(f"{nombre} debe incluir la columna Año")
    obtenidos = sorted(int(a) for a in valor["Año"])
    esperados = sorted(f["Año"] for f in filas)
    if obtenidos != esperados:
        raise Falla(f"{nombre} no tiene las filas correctas "
                    f"(tiene {len(obtenidos)}, se esperaban {len(esperados)}); revise la condición")
    por_anio = {f["Año"]: f for f in filas}
    for columna in valor.columns:
        for anio, dato in zip(valor["Año"], valor[columna]):
            esperado = por_anio[int(anio)].get(columna)
            if esperado is not None and abs(float(dato) - esperado) > 0.01:
                raise Falla(f"la columna {columna} de {nombre} no tiene los valores correctos")


def total(filas, columna):
    return sum(f[columna] for f in filas)


def con_saldo(filas):
    return [{**f, "Saldo": f["Nacimientos"] - f["Defunciones"]} for f in filas]


def donde(filas, condicion):
    return [f for f in filas if condicion(f)]


def funcion(modulo, nombre):
    if not hasattr(modulo, nombre):
        raise Falla(f"falta la función {nombre}")
    return getattr(modulo, nombre)


def devuelve(valor, nombre):
    if valor is None:
        raise Falla(f"{nombre} no devuelve nada; ¿falta el return?")
    return valor


def tabla_pandas(filas):
    import pandas as pd
    return pd.DataFrame(con_saldo(filas))


# ------------------------------------------------------------------ datos.py
def probar_datos(modulo, filas, ruta):
    cargar = funcion(modulo, "cargar_datos")
    original = devuelve(cargar(str(ruta)), "cargar_datos")
    tabla(original, "cargar_datos", filas)
    if cargar("archivo_que_no_existe.csv") is not None:
        raise Falla("con un archivo inexistente cargar_datos debe devolver None")
    nueva = devuelve(funcion(modulo, "agregar_saldo")(original), "agregar_saldo")
    if "Saldo" not in nueva.columns:
        raise Falla("agregar_saldo debe crear la columna Saldo")
    tabla(nueva, "agregar_saldo", con_saldo(filas))
    if "Saldo" in original.columns:
        raise Falla("agregar_saldo cambió la tabla original; trabaje sobre una copia")

    # preparar_datos: la única puerta de entrada, sin parámetros, usando RUTA.
    preparar = funcion(modulo, "preparar_datos")
    if not hasattr(modulo, "RUTA"):
        raise Falla("datos.py debe tener la constante RUTA con la ubicación del CSV")
    lista = devuelve(preparar(), "preparar_datos")
    if "Saldo" not in getattr(lista, "columns", []):
        raise Falla("preparar_datos debe devolver la tabla con la columna Saldo (use agregar_saldo)")
    tabla(lista, "preparar_datos", con_saldo(filas))
    ruta_real = modulo.RUTA
    modulo.RUTA = Path(ruta.parent / "archivo_que_no_existe.csv")
    try:
        if preparar() is not None:
            raise Falla("si el CSV no existe, preparar_datos debe devolver None")
    finally:
        modulo.RUTA = ruta_real


# ------------------------------------------------------------------ analisis.py
def probar_analisis(modulo, filas, ruta):
    datos = tabla_pandas(filas)
    filas = con_saldo(filas)
    filtrar = funcion(modulo, "filtrar_periodo")
    for inicio, fin in ((1983, 1991), (2017, 2017)):
        tabla(devuelve(filtrar(datos, inicio, fin), "filtrar_periodo"), "filtrar_periodo",
              donde(filas, lambda f: inicio <= f["Año"] <= fin))
    menores = funcion(modulo, "anios_saldo_menor")
    for limite in (41000, 52500):
        tabla(devuelve(menores(datos, limite), "anios_saldo_menor"), "anios_saldo_menor",
              donde(filas, lambda f: f["Saldo"] < limite), ["Año", "Saldo"])
    parte = filas[10:33]
    resultado = devuelve(funcion(modulo, "resumen")(datos.iloc[10:33]), "resumen")
    if not isinstance(resultado, dict):
        raise Falla("resumen debe devolver un diccionario")
    numero(resultado, "anios", len(parte))
    numero(resultado, "total_nacimientos", total(parte, "Nacimientos"))
    numero(resultado, "total_defunciones", total(parte, "Defunciones"))
    numero(resultado, "promedio_nacimientos", total(parte, "Nacimientos") / len(parte))
    for columna in ("Nacimientos", "Defunciones", "Saldo"):
        mejor = max(parte, key=lambda f: f[columna])
        valor = devuelve(funcion(modulo, "anio_mayor")(datos.iloc[10:33], columna), "anio_mayor")
        if not isinstance(valor, tuple) or valor != (mejor["Año"], mejor[columna]):
            raise Falla("anio_mayor debe devolver la tupla (año, valor) del máximo de la columna")
    propia = funcion(modulo, "mi_pregunta")
    if not (propia.__doc__ or "").strip():
        raise Falla("mi_pregunta debe tener su pregunta escrita como docstring")
    copia = datos.copy()
    devuelve(propia(datos), "mi_pregunta")
    if not datos.equals(copia):
        raise Falla("mi_pregunta cambió la tabla recibida; trabaje sobre una copia")


# ------------------------------------------------------------------ graficos.py
def revisar_ejes(ejes, nombre, imagen):
    if not hasattr(ejes, "get_lines"):
        raise Falla(f"{nombre} debe devolver el resultado de datos.plot (los ejes)")
    if not imagen.exists():
        raise Falla(f"{nombre} debe guardar la imagen en el archivo recibido (plt.savefig)")
    if not ejes.get_title():
        raise Falla(f"al gráfico de {nombre} le falta el título")
    if not ejes.get_ylabel():
        raise Falla(f"al gráfico de {nombre} le falta la etiqueta del eje Y")


def revisar_lineas(ejes, nombre, filas):
    lineas = ejes.get_lines()
    if len(lineas) != 2:
        raise Falla(f"{nombre} debe dibujar dos líneas: Nacimientos y Defunciones")
    anios = [f["Año"] for f in filas]
    for linea, columna in zip(lineas, ("Nacimientos", "Defunciones")):
        if [int(x) for x in linea.get_xdata()] != anios:
            raise Falla(f"en {nombre} el eje X no tiene los años correctos")
        if [int(y) for y in linea.get_ydata()] != [f[columna] for f in filas]:
            raise Falla(f"en {nombre} las líneas no son Nacimientos y Defunciones, en ese orden")


def probar_graficos(modulo, filas, ruta):
    import matplotlib.pyplot as plt
    datos = tabla_pandas(filas)
    filas = con_saldo(filas)
    with tempfile.TemporaryDirectory() as carpeta:
        imagen = Path(carpeta) / "tendencia.png"
        ejes = devuelve(funcion(modulo, "graficar_tendencia")(datos, str(imagen)),
                        "graficar_tendencia")
        revisar_ejes(ejes, "graficar_tendencia", imagen)
        if not ejes.get_xlabel():
            raise Falla("al gráfico de graficar_tendencia le falta la etiqueta del eje X")
        revisar_lineas(ejes, "graficar_tendencia", filas)
        plt.close("all")

        inicio, fin = 1983, 2001
        imagen = Path(carpeta) / "periodo.png"
        ejes = devuelve(funcion(modulo, "graficar_periodo")(datos, inicio, fin, str(imagen)),
                        "graficar_periodo")
        revisar_ejes(ejes, "graficar_periodo", imagen)
        revisar_lineas(ejes, "graficar_periodo", donde(filas, lambda f: inicio <= f["Año"] <= fin))
        if str(inicio) not in ejes.get_title() or str(fin) not in ejes.get_title():
            raise Falla("el título de graficar_periodo debe mostrar el año inicial y el final")
        plt.close("all")

        inicio, fin = 2005, 2019
        imagen = Path(carpeta) / "saldo.png"
        ejes = devuelve(funcion(modulo, "graficar_saldo")(datos, inicio, fin, str(imagen)),
                        "graficar_saldo")
        revisar_ejes(ejes, "graficar_saldo", imagen)
        esperadas = [f["Saldo"] for f in donde(filas, lambda f: inicio <= f["Año"] <= fin)]
        alturas = [round(barra.get_height()) for barra in ejes.patches]
        if len(alturas) != len(esperadas):
            raise Falla(f"graficar_saldo debe dibujar una barra por año del periodo "
                        f"(tiene {len(alturas)}, se esperaban {len(esperadas)})")
        if alturas != esperadas:
            raise Falla("las barras de graficar_saldo no tienen los valores de la columna Saldo")
        plt.close("all")


# ------------------------------------------------------------------ app.py
def probar_app(modulo, filas, ruta):
    import matplotlib.pyplot as plt
    # Se recorre el menú simulando lo que escribiría una persona.
    teclas = iter(["1", "2", "2000", "2005", "3", "abc", "3", "30000", "4", "5",
                   "6", "7", "1990", "x", "7", "1990", "2010", "8", "2010", "2020", "9", "0"])
    entrada_real, mostrar_real = builtins.input, plt.show
    builtins.input = lambda mensaje="": next(teclas)
    plt.show = lambda *a, **k: None
    try:
        funcion(modulo, "main")()
    except StopIteration:
        raise Falla("el menú no termina con la opción 0")
    except ValueError:
        raise Falla("el programa se cae al escribir letras donde va un número")
    finally:
        builtins.input, plt.show = entrada_real, mostrar_real
        plt.close("all")
    if next(teclas, None) is not None:
        raise Falla("el menú terminó antes de elegir la opción 0; revise que main use preparar_datos")
    for nombre in ("grafico.png", "grafico_periodo.png", "grafico_saldo.png"):
        if not (ruta.parent / nombre).exists():
            raise Falla(f"el menú no guardó {nombre} en la carpeta proyecto; "
                        f'use Path(__file__).parent / "{nombre}"')


PRUEBAS = {"datos": probar_datos, "analisis": probar_analisis,
           "graficos": probar_graficos, "app": probar_app}


def revisar(clave, raiz, filas):
    """Importa el módulo que está dentro de raiz, parado en otra carpeta."""
    carpeta = raiz / CARPETA
    if not (carpeta / CSV).exists():
        raise Falla(f"falta {CSV} en la carpeta {CARPETA}")
    for modulo in MODULOS:
        sys.modules.pop(modulo, None)
    sys.path.insert(0, str(carpeta))
    try:
        with tempfile.TemporaryDirectory() as ajena:
            os.chdir(ajena)
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    PRUEBAS[clave](importlib.import_module(clave), filas, carpeta / CSV)
            finally:
                os.chdir(BASE)
    finally:
        sys.path.remove(str(carpeta))


def main():
    os.environ["MPLBACKEND"] = "Agg"   # los gráficos no abren ventanas durante la revisión
    try:
        import matplotlib  # noqa: F401
        import pandas  # noqa: F401
    except ImportError:
        sys.exit("Falta instalar:  python -m pip install pandas matplotlib")
    claves = sys.argv[1:] or list(PRUEBAS)
    desconocidas = [c for c in claves if c not in PRUEBAS]
    if desconocidas:
        sys.exit(f"No conozco {desconocidas}. Use datos, analisis, graficos o app.")
    reales = leer(BASE / CARPETA / CSV)
    logradas = 0
    with tempfile.TemporaryDirectory() as temporal:
        # Copia de la carpeta del proyecto, pero con otros datos en el CSV.
        alterna = Path(temporal)
        cambiados = otros_datos(reales)
        shutil.copytree(BASE / CARPETA, alterna / CARPETA,
                        ignore=shutil.ignore_patterns("*.png", "__pycache__"))
        with open(alterna / CARPETA / CSV, "w", encoding="utf-8", newline="") as salida:
            escritor = csv.DictWriter(salida, fieldnames=list(cambiados[0]))
            escritor.writeheader()
            escritor.writerows(cambiados)
        for clave in claves:
            nombre = f"{clave:<9}{CARPETA}/{clave}.py"
            etapa = "reales"
            try:
                if clave == "app":
                    # app guarda imágenes: se prueba solo en la copia para no ensuciar su carpeta.
                    etapa = "otros"
                    revisar(clave, alterna, cambiados)
                else:
                    revisar(clave, BASE, reales)
                    etapa = "otros"
                    revisar(clave, alterna, cambiados)
            except (Exception, SystemExit) as error:
                if isinstance(error, Falla):
                    mensaje = str(error)
                else:
                    mensaje = f"error {type(error).__name__}: {error}"
                if isinstance(error, FileNotFoundError):
                    mensaje += "\n      Revise RUTA en datos.py: carpeta de __file__ + nombre del CSV"
                elif "NoneType" in str(error):
                    mensaje += "\n      Algo devolvió None: ¿revisó el caso en que la tabla es None?"
                elif isinstance(error, ImportError):
                    mensaje += "\n      ¿Ya escribió las funciones que este archivo importa?"
                elif etapa == "otros" and clave != "app":
                    mensaje += " (con otros datos: calcule con código, sin valores a mano)"
                print(f"  ✘ {nombre}: {mensaje}")
            else:
                logradas += 1
                print(f"  ✔ {nombre}")
    print(f"\nLogrado: {logradas} de {len(claves)}")


if __name__ == "__main__":
    main()
