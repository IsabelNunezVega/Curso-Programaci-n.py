"""FILTRO 3 · RETO — Su propio año
Cargue el CSV en datos y cree:

  MI_ANIO              su año de nacimiento (número entre 1950 y 2024)
  desde_mi_anio        registros desde MI_ANIO en adelante (incluido)
  muchas_defunciones   registros con más de 25000 defunciones
  registro_mi_anio        el registro del año MI_ANIO

Muestre cada tabla y su cantidad de filas.
RESULTADO ESPERADO: muchas_defunciones tiene 5 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r3
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA)

MI_ANIO = 1986 # su año de nacimiento (número entre 1950 y 2024)

filtro = datos["Año"] >= MI_ANIO # condición para filtrar los años mayores o iguales a MI_ANIO
desde_mi_anio = datos[filtro] # tabla con los registros desde MI_ANIO

filtro = datos["Defunciones"] > 25000 # condición para filtrar los años con más de 25000 defunciones
muchas_defunciones = datos[filtro] # tabla con los registros con más de 25000 defunciones  
filtro = datos["Año"] == MI_ANIO # condición para filtrar el año MI_ANIO 
registro_mi_anio = datos[datos["Año"] == MI_ANIO] # tabla con el registro del año MI_ANIO

print("Tabla desde mi año:\n", desde_mi_anio) # muestra la tabla con los registros desde MI_ANIO
print("Cantidad de filas desde mi año:", len(desde_mi_anio)) # muestra
print("Tabla con muchas defunciones:\n", muchas_defunciones) # muestra la tabla con los registros con más de 25000 defunciones
print("Cantidad de filas con muchas defunciones:", len(muchas_defunciones)) # muestra la cantidad de filas de la tabla con más de 25000 defunciones
print("Registro de mi año:\n", registro_mi_anio) # muestra el registro del año MI_ANIO
