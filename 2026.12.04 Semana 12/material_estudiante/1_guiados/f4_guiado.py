"""FILTRO 4 · GUIADO — DOS condiciones
Regla: cada condición va entre paréntesis.  &  significa "y",  |  significa "o".

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. noventas: años desde 1990 Y hasta 1999.
  3. extremos: más de 80000 nacimientos O más de 25000 defunciones.
  4. setentas: años de 1970 a 1979 usando between.
  5. Muestre las tres tablas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g4
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA)



filtro = (datos["Año"] >= 1990) & (datos["Año"] <= 1999) # condición para filtrar los años desde 1990 y hasta 1999
noventas = datos[filtro] # tabla con los años desde 1990 y hasta 1999

filtro = (datos["Nacimientos"] > 80000) | (datos["Defunciones"] > 25000) # condición para filtrar los años con más de 80000 nacimientos o más de 25000 defunciones
extremos = datos[filtro] # tabla con los años con más de 80000 nacimientos o más de 25000 defunciones

filtro = datos["Año"].between(1970, 1979) # condición para filtrar los años de 1970 a 1979
setentas = datos[filtro] # tabla con los años de 1970 a 1979

print("Tabla de los años 1990 a 1999:\n", noventas) # muestra la tabla con los años desde 1990 y hasta 1999
print("Tabla de los años con más de 80000 nacimientos o más de 25000 defunciones:\n", extremos) # muestra la tabla con los años con más de 80000 nacimientos o más de 25000 defunciones
print("Tabla de los años de 1970 a 1979:\n", setentas) # muestra la tabla con los años de 1970 a 1979