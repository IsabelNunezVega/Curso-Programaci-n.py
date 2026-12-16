"""PROYECTO · PARTE 1 (GUIADA) — datos.py: la única puerta de entrada a los datos
Este es el ÚNICO archivo del proyecto que sabe dónde está el CSV y cómo se lee.
Los demás archivos le piden la tabla a este. No usa menú ni input.

PASOS
  1. Importe pandas con el alias pd, y Path desde la biblioteca pathlib.

  2. Cree la constante RUTA: la carpeta donde está ESTE archivo (use __file__ y .parent)
     unida con el nombre "nacimientos_defunciones.csv".
     Es la única vez que el nombre del CSV aparece en todo el proyecto.

  3. Función cargar_datos(ruta)
       - Intente leer el CSV que está en ruta y devuelva la tabla.
       - Si el archivo no existe (FileNotFoundError), muestre un mensaje claro
         y devuelva None. El programa NO debe caerse.

  4. Función agregar_saldo(datos)
       - Haga una COPIA de la tabla recibida.
       - En la copia, cree la columna "Saldo" = Nacimientos menos Defunciones.
       - Devuelva la copia. La tabla original no debe cambiar.

  5. Función preparar_datos()          (no recibe parámetros)
       - Use cargar_datos con RUTA.
       - Si lo que obtuvo es None, devuelva None.
       - Si no, devuelva la tabla con el saldo agregado (use agregar_saldo).
     Esta es la función que usarán analisis.py, graficos.py y app.py.

  6. Al final, dentro de  if __name__ == "__main__":
       - Muestre las primeras filas de lo que devuelve preparar_datos.
       - Pruebe cargar_datos con un archivo que no existe y muestre qué devuelve.

Ejecute:  python proyecto/datos.py
Compruebe: python verificar.py datos

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

# Escriba TODO su código debajo de esta línea
from pathlib import Path

import pandas as pd

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

def cargar_datos(ruta):
     try: 
         datos = pd.read_csv(ruta)
         return datos
     except FileNotFoundError:
          print(f"No se encontró el archivo {ruta}")
          return None

def agregar_saldo(datos):
     """Devuelve una copia de la tabla con la columna Saldo."""
     copia = datos.copy()
     copia["Saldo"] = copia["Nacimientos"] - copia["Defunciones"]
     return copia


def preparar_datos():
     datos = cargar_datos(RUTA)
     if datos is None:
          return None
     return agregar_saldo(datos)

if __name__ == "__main__":
     print("Este es datos.py: la única puerta de entrada a los datos")
     tabla = preparar_datos()
     if tabla is not None:
          print(tabla.head())
     resultado = cargar_datos("archivo_no_existe")
     print("Resultado con archivo inexistente:", resultado)
