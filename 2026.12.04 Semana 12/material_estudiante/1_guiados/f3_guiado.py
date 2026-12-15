"""FILTRO 3 · GUIADO — Filtrar con UNA condición

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Muestre la condición datos["Año"] >= 2010 sola. Observe: salen True y False.
  3. Use esa condición dentro de datos[...] y guárdela en desde_2010.
  4. Guarde en muchos_nacimientos los años con más de 80000 nacimientos.
  5. Muestre ambas tablas y cuántas filas tiene cada una.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g3
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA)

filtro = datos["Año"] >= 2010 # condición para filtrar los años mayores o iguales a 2010
desde_2010 = datos[filtro]

filtro = datos["Nacimientos"] > 80000 # condición para filtrar los años con más de 80000 nacimientos
muchos_nacimientos = datos[filtro] # tabla con los años con


print("Tabla desde 2010:\n", desde_2010) # muestra la tabla con los años mayores o iguales a 2010
print("Cantidad de filas desde 2010:", len(desde_2010)) # muestra la cantidad de filas de la tabla desde 2010
print("Datos con más de 80000 nacimientos:\n", muchos_nacimientos) # muestra la tabla con los años con más de 80000 nacimientos
print("Cantidad de filas con más de 80000 nacimientos:", len(muchos_nacimientos)) # muestra la cantidad de filas de la tabla con más de 80000 nacimientos