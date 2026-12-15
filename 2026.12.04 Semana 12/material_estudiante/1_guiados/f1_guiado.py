"""FILTRO 1 · GUIADO — Cargar y mirar los datos
Escriba usted cada línea mientras el docente la explica.

PASOS
  1. Importe pandas con el alias pd.
  2. Cree RUTA (vea abajo) y lea ese archivo en la variable datos.
  3. Muestre las primeras 5 filas (head).
  4. Muestre las últimas 3 filas (tail).
  5. Muestre cuántas filas y columnas hay (shape).
  6. Muestre la lista de nombres de las columnas (columns).

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Ejecute:  python 1_guiados/f1_guiado.py
Compruebe: python verificar.py g1
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA)

print("Primeras 5 filas:\n", datos.head()) # muestra las primeras 5 filas
print("\nÚltimas 3 filas:\n", datos.tail(3)) #parametrice el número de filas a mostrar desde el fiinal en 3
print("\nNúmero de filas y columnas:\n", datos.shape) # muestra el número de filas y columnas
print("\nNombres de las columnas:\n", list (datos.columns)) # muestra los nombres de