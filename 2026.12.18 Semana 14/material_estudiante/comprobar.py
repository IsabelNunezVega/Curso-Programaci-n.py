"""Comprobar la prueba · semana 14

Revisa SOLO que nuestros archivos se puedan abrir y que existan las funciones pedidas.
NO revisa si los resultados son correctos: eso lo califica el profesor.

Uso (con la terminal en material_estudiante):
    python comprobar.py

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

import ast
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):  # evita errores de codificación en la consola de Windows
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE = Path(__file__).parent
CARPETA = BASE / "examen"

PEDIDO = {
    "fundamentos.py": ["a_gwh", "pedir_anio"],
    "datos.py": ["cargar_datos", "agregar_total", "preparar_datos"],
    "analisis.py": ["resumen", "planta_record"],
    "graficos.py": ["graficar_por_anio"],
    "app.py": ["main"],
}


def funciones_definidas(arbol):
    return {n.name for n in arbol.body if isinstance(n, ast.FunctionDef)}


def se_puede_importar(modulo):
    entorno = dict(os.environ, MPLBACKEND="Agg", PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, "-c", f"import {modulo}"], cwd=CARPETA,
                       capture_output=True, text=True, timeout=60, env=entorno,
                       stdin=subprocess.DEVNULL, encoding="utf-8")
    if r.returncode == 0:
        return ""
    lineas = [l for l in r.stderr.strip().splitlines() if l.strip()]
    return lineas[-1] if lineas else "error al importar"


def revisar(nombre, funciones):
    ruta = CARPETA / nombre
    try:
        arbol = ast.parse(ruta.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [f"no existe {nombre}"]
    except SyntaxError as error:
        return [f"error de sintaxis en la línea {error.lineno}: {error.msg}"]
    problemas = [f"falta la función {f}" for f in funciones if f not in funciones_definidas(arbol)]
    if not problemas:
        error = se_puede_importar(nombre[:-3])
        if error:
            problemas.append(f"al importarlo: {error}  (¿tiene código fuera de funciones o del __main__?)")
    return problemas


def revisar_word():
    ruta = BASE / "Plantilla_Entrega_Prueba_Semana_14.docx"
    if not ruta.exists():
        return ["no encuentro Plantilla_Entrega_Prueba_Semana_14.docx en esta carpeta"]
    try:
        with zipfile.ZipFile(ruta) as z:
            xml = z.read("word/document.xml").decode("utf-8", "ignore")
    except (zipfile.BadZipFile, KeyError):
        return ["el archivo Word no se puede abrir"]
    pendientes = re.sub(r"<[^>]+>", "", xml).count("Escriba aquí...")
    return [f"faltan {pendientes} casilla(s) por completar en el Word"] if pendientes else []


def main():
    listos = 0
    for nombre, funciones in PEDIDO.items():
        problemas = revisar(nombre, funciones)
        listos += not problemas
        print(f"  {'✔' if not problemas else '✘'}  {nombre}")
        for problema in problemas:
            print(f"       → {problema}")
    problemas = revisar_word()
    print(f"  {'✔' if not problemas else '✘'}  Plantilla_Entrega_Prueba_Semana_14.docx")
    for problema in problemas:
        print(f"       → {problema}")
    print(f"\n{listos} de 5 archivos de código se pueden abrir y tienen lo pedido.")
    print("Recordamos: ✔ NO significa que el resultado sea correcto. Probamos cada función nosotros.")


if __name__ == "__main__":
    main()
