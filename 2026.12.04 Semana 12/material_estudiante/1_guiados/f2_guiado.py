"""FILTRO 2 · GUIADO — Columnas y cálculos

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Guarde la columna "Nacimientos" en nacimientos (un par de corchetes: una columna).
  3. Guarde en tabla las columnas "Año" y "Nacimientos" (doble corchete: una tabla).
  4. Guarde en promedio_nacimientos el promedio de nacimientos.
  5. Guarde en max_nacimientos el valor más alto.
  6. Muestre tabla.head(), el promedio con 2 decimales y el máximo.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g2
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA)

nacimientos = datos["Nacimientos"] # columna "Nacimientos"
promedio_nacimientos = nacimientos.mean() # promedio de nacimientos
max_nacimientos = nacimientos.max() # valor más alto de nacimientos

filtro = ["Año", "Nacimientos"] # tabla con columnas "Año" y "Nacimientos"
tabla = datos[filtro]

print("Tabla Filtrada:\n", tabla.head()) #  muestra las primeras 5 filas de la tabla filtrada
print(f"Promedio de nacimientos: {promedio_nacimientos:.2f}") # muestra el promedio de nacimientos con 2 decimales
print(f"Cantidad máxima de nacimientos: {max_nacimientos}") # muestra el valor  más alto de nacimientos

