"""FILTRO 2 · RETO — Las defunciones
Cargue el CSV en datos y cree:

  tabla_defunciones      tabla con las columnas "Año" y "Defunciones"
  total_defunciones      suma de todas las defunciones
  promedio_defunciones   promedio
  max_defunciones        valor más alto
  min_defunciones        valor más bajo

Muestre los resultados con un mensaje claro para cada uno.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r2
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
datos = pd.read_csv(RUTA)

defunciones = datos["Defunciones"] # columna "Defunciones"
promedio_defunciones = defunciones.mean() # promedio de defunciones
max_defunciones = defunciones.max() # valor más alto de defunciones

filtro = ["Año", "Defunciones"] # tabla con columnas "Año" y "Defunciones"
tabla = datos[filtro]
datos[["Año", "Defunciones"]]

print("Tabla Filtrada:\n", tabla.head()) #  muestra las primeras 5 filas de la tabla filtrada
print(f"Promedio de defunciones: {promedio_defunciones:.2f}") # muestra el promedio de defunciones con 2 decimales
print(f"Cantidad máxima de defunciones: {max_defunciones}") # muestra el valor  más alto de defunciones
