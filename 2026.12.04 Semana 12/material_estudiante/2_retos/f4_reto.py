"""FILTRO 4 · RETO — Combine condiciones
Cargue el CSV en datos y cree:

  dos_mil     años del 2000 al 2009
  criticos    menos de 60000 nacimientos Y más de 25000 defunciones
  orillas     años anteriores a 1955 O posteriores a 2020
  intermedios desde el año 2000, con nacimientos entre 70000 y 75000

RESULTADO ESPERADO: criticos tiene 5 filas y orillas tiene 9.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r4
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA)

filtro = datos["Año"].between (2000,2009) # condición para filtrar los años desde 2000 y hasta 2009
dos_mil = datos[filtro] # tabla con los años desde 2000 y hasta 2009  

filtro = (datos["Nacimientos"] < 60000) & (datos["Defunciones"] > 25000) # condición para filtrar los años con menos de 60000 nacimientos y más de 25000 defunciones
criticos = datos[filtro] # tabla con los años con menos de 60000 nacimientos y más de 25000 defunciones

filtro = (datos["Año"] < 1955) | (datos["Año"] > 2020) # condición para filtrar los años anteriores a 1955 o posteriores a 2020
orillas = datos[filtro] # tabla con los años anteriores a 1955 o posteriores a 2020

filtro = (datos["Año"] >= 2000) & (datos["Nacimientos"].between(70000, 75000)) # condición para filtrar los años desde 2000 con nacimientos entre 70000 y 75000
intermedios = datos[filtro] # tabla con los años desde 2000 con nacimientos entre 70000 y 75000

print("Tabla de los años 2000 a 2009:\n", dos_mil) # muestra la tabla con los años desde 2000 y hasta 2009
print("Tabla de los años con menos de 60000 nacimientos y más de 25000 defunciones:\n", criticos) # muestra la tabla con los años con menos de 60000 nacimientos y más de 25000 defunciones
print("Tabla de los años anteriores a 1955 o posteriores a 2020:\n", orillas) # muestra la tabla con los años anteriores a 1955 o posteriores a 2020
print("Tabla de los años desde 2000 con nacimientos entre 70000 y 75000:\n", intermedios) # muestra la tabla con los años desde 2000 con nacimientos entre 70000 y 75000