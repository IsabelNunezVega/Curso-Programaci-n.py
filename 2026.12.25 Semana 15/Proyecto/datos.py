"""PROYECTO · PARTE 1 (GUIADA) — datos.py:Cargar, limpiar y unificar los datos de combustibles entre los años 2020-2024 para las gasolinas súper, regular y diésel 50
Fuentes:
Ventas_Colones_2005-2025.xlsx Contienes ingresos en miles de colones
Ventas_Mensuales_en_Terminales_y_Aeropuertos_2020-2024.xlsx
Nota: mantener sepraradas las unidades (miles de colones vs litros)"""

# 1. Revisar rutas (ARCHIVO_COLONES y ARCHIVO_TERMINALES) 
# 2. Leer ambos archivos por separado 
# 3. Recorrer filas/registros y filtrar por ANIOS y PRODUCTOS 
# 4. Devolver datos_colones y datos_litros por separado

#Ingrese el código acá
from pathlib import Path
import pandas as pd

p = Path(__file__).resolve().parent / "Ventas_Colones_2005-2025.xlsx"

BASE_DIR = Path(__file__).resolve().parent                                                
ARCHIVO_COLONES = BASE_DIR / "Ventas_Colones_2005-2025.xlsx"     
ARCHIVO_TERMINALES = BASE_DIR / "Ventas_Mensuales_en_Terminales_y_Aeropuertos_2020-2024.xlsx"                          

ANIOS = [2020, 2021, 2022, 2023, 2024] #La cantidad de años que voy a filtrar en mi proyecto

PRODUCTO = { #Estos son los tipos de combustible que requiero traer de mis archivos de excel
     "GASOLINA SUPER ( SUPERIOR )": "Súper",
     "GASOLINA PLUS 91 ( REGULAR )": "Regular",
     "DIESEL 50": "Diésel 50",
} 

MESES = { #Acá se van a llamar los meses que se requieren de ambos archivos, se tiene que tener cuidado con los meses de septiembre, ya que en un archivo se encuentra como SEP y en otro como SET
     "ENE": 1, "FEB": 2, "MAR": 3, "ABR": 4, "MAY": 5, "JUN": 6, "JUL": 7, "AGO": 8, "SEP": 9, "SET": 9, "OCT": 10, "NOV":11, "DIC":12
} 

def limpiar_texto(texto): #Se realiza una limpieza de los datos por si se encuentran espacios en blanco dentro de las tablas de Excel 
     if texto is None or pd.isna(texto):
          return ""
     return str(texto).strip().upper()

def buscar_columna_producto(columnas):
     for col in columnas:
          if col is None or pd.isna(col):
               continue
          if "PRODUCTO" in limpiar_texto(col):
               return col
     return None

def cargar_datos():
# 1. Revisar que existan ambos archivos antes de leer
     if not ARCHIVO_COLONES.exists():
          print("No se encontró el archivo de colones:", ARCHIVO_COLONES)
          return [], []
     if not ARCHIVO_TERMINALES.exists():
          print("No se encontró el archivo de terminales:", ARCHIVO_TERMINALES)
          return [], []

     datos_colones = []  # Miles de colones (2020-2024)
     datos_litros = []   # Litros (2020-2024)
     productos_validos = {limpiar_texto(p) for p in PRODUCTO.keys()}

# 2. Leer pestaña por año en ambos archivos
     for anio in ANIOS:
          hoja = str(anio)
          tabla_colones = pd.read_excel(ARCHIVO_COLONES, sheet_name=hoja, header=0)
          tabla_litros = pd.read_excel(ARCHIVO_TERMINALES, sheet_name=hoja, header=0)

     #Normalizar los nombres de las columnas por si tienen espacios o mayúsculas
          tabla_colones.columns = [limpiar_texto(col) for col in tabla_colones.columns]
          tabla_litros.columns = [limpiar_texto(col) for col in tabla_litros.columns]

     #Unificar el nombre de la colunma de producto en ambas tablas
          tabla_colones = tabla_colones.rename(columns={"PRODUCTOS": "PRODUCTO"})
          tabla_litros = tabla_litros.rename(columns={"PRODUCTOS": "PRODUCTO"})  

          col_colones = buscar_columna_producto(tabla_colones.columns)
          col_litros = buscar_columna_producto(tabla_litros.columns)

          if col_colones is None:
               print(f"Falta columna producto en colones [{hoja}]:", [repr(c) for c in tabla_colones.columns])
               continue
          if col_litros is None:
               print(f"Falta columna producto en litros [{hoja}]:", [repr(c) for c in tabla_litros.columns])
               continue

	#Limpiar la columna de producto antes de filtrar
          tabla_colones["PRODUCTO_LIMPIO"] = tabla_colones[col_colones].apply(limpiar_texto)
          tabla_litros["PRODUCTO_LIMPIO"] = tabla_litros[col_litros].apply(limpiar_texto)

          tabla_colones = tabla_colones[tabla_colones["PRODUCTO_LIMPIO"].isin(productos_validos)].copy()
          tabla_litros = tabla_litros[tabla_litros["PRODUCTO_LIMPIO"].isin(productos_validos)].copy()

     #Guarda el año explícitamente en cada tabla
          tabla_colones["ANIO"] = anio
          tabla_litros["ANIO"] = anio

          datos_colones.append(tabla_colones)
          datos_litros.append(tabla_litros)

     return datos_colones, datos_litros

if __name__ == "__main__":
     datos_colones, datos_litros = cargar_datos()
     print("Cantidad de hojas cargadas (colones):", len(datos_colones))
     print("Cantidad de hojas cargadas (litros):", len(datos_litros))
     
     if datos_colones:
          print("Columnas colones 2020:", list(datos_colones[0].columns))
          print("Columnas litros 2020:", list(datos_litros[0].columns))
          