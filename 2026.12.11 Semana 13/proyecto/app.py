"""PROYECTO · PARTE 4 (GUIADA) — app.py: el menú que une todo
Este es el ÚNICO archivo que conversa con la persona: usa input, muestra resultados
y abre las ventanas de los gráficos. No hace cálculos ni filtros propios: los pide.

PASOS
  1. Importe lo necesario de datos (preparar_datos), de analisis y de graficos,
     y pyplot de matplotlib con el alias plt.

  2. Las imágenes se guardan en la carpeta del proyecto: arme cada nombre con la
     carpeta de ESTE archivo (use __file__ y .parent).

  3. Función main()
       a. Pida la tabla con preparar_datos. Si es None, termine.
       b. Repita este menú hasta que elijan 0:
            1. Resumen general
            2. Ver un periodo                   (pide año inicial y final)
            3. Años con saldo menor que un límite
            4. Año récord de nacimientos y de defunciones
            5. Mi pregunta                      (muestre la pregunta y su respuesta)
            6. Gráfico de tendencia             (guarda grafico.png y lo muestra)
            7. Gráfico de un periodo            (pide los años; guarda grafico_periodo.png)
            8. Barras del saldo de un periodo   (pide los años; guarda grafico_saldo.png)
            0. Salir
       c. Si escriben letras donde va un número, el programa no debe caerse:
          avise y vuelva al menú (try/except ValueError).
       d. Si la opción no existe, avise.

  4. Llame a main() dentro de  if _ _name__ == "__main__":

Ejecute:  python proyecto/app.py
Compruebe: python verificar.py app

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

# Escriba TODO su código debajo de esta línea
import sys
from pathlib import Path

import matplotlib.pyplot as plt

from datos import preparar_datos
from analisis import resumen, filtrar_periodo, anios_saldo_menor, anio_mayor, mi_pregunta
from graficos import graficar_tendencia, graficar_periodo, graficar_saldo

CARPETA = Path(__file__).parent

def mostrar_menu():
   print("\n---- SISTEMA DE ANÁLISIS DE NACIMIENTOS Y DEFUNCIONES ----")
   print("1 - Resumen general")
   print("2 - Ver un periodo")
   print("3 - Años con saldo menor que un límite")
   print("4 - Año récord de nacimientos y de defunciones")
   print("5 - Mi pregunta")
   print("6 - Gráfico de tendencia")
   print("7 - Gráfico de un periodo")
   print("8 - Barras del saldo de un periodo")
   print("0 - Salir")

def pedir_periodo():
    """Pide año inicial y final. Devuelve (inicio, fin) o None si no son números."""
    try:
        inicio = int(input("Ingrese el año inicial: "))
        fin = int(input("Ingrese el año final: "))
    except ValueError:
        print("Por favor, ingrese un número válido para los años.")
        return None
    return inicio, fin
def pausar():
    if sys.stdin.isatty():
        input("\nPresione Enter para volver al menú...")

def main():
    df = preparar_datos()
    if df is None:
        input("No puedo analizar, no se cargaron los datos... Enter para salir")
        return

    while True:
        mostrar_menu()
        opcion = input("Elija una opción: ").strip()
       
        if opcion == "1":
            data = resumen(df)
            etiquetas = {
                "anios": "Años analizados",
                "total_nacimientos": "Total de nacimientos",
                "total_defunciones": "Total de defunciones",
                "promedio_nacimientos": "Promedio de nacimientos",
            }
            for clave, valor in data.items():
                print(f"{etiquetas[clave]}: {valor:,}")

        elif opcion == "2":
            periodo = pedir_periodo()
            if periodo is None:
                continue
            print(filtrar_periodo(df, *periodo))

        elif opcion == "3":
            try:
                limite = int(input("Ingrese el límite de saldo: "))
            except ValueError:
                print("Por favor, ingrese un número válido.")
                continue
            resultado = anios_saldo_menor(df, limite)
            if resultado.empty:
                print("Ningún año tiene un saldo menor a ese límite.")
            else:
                print(resultado.to_string(index=False))

        elif opcion == "4":
            anio_nac, valor_nac = anio_mayor(df, "Nacimientos")
            anio_def, valor_def = anio_mayor(df, "Defunciones")
            print(f"Récord de nacimientos: {anio_nac} ({valor_nac:,})")
            print(f"Récord de defunciones: {anio_def} ({valor_def:,})")
            pausar()

        elif opcion == "5":
            anio, saldo = mi_pregunta(df)
            print("\n" + "=" * 50)
            print("Pregunta:", mi_pregunta.__doc__)
            print(f"Respuesta: {anio} con un saldo de {saldo:,}")
            print("=" * 50)
            pausar()

        elif opcion == "6":
            graficar_tendencia(df, CARPETA / "grafico.png")
            plt.show()
            plt.close("all")         

        elif opcion == "7":
            periodo = pedir_periodo()
            if periodo is None:
                continue
            inicio, fin = periodo
            if filtrar_periodo(df, inicio, fin).empty:
                print("No hay datos en ese periodo.")
                continue
            graficar_periodo(df, inicio, fin, CARPETA / "grafico_periodo.png")
            plt.show()
            plt.close("all")          

        elif opcion == "8":
            periodo = pedir_periodo()
            if periodo is None:
                continue
            inicio, fin = periodo
            if filtrar_periodo(df, inicio, fin).empty:
                print("No hay datos en ese periodo.")
                continue
            graficar_saldo(df, inicio, fin, CARPETA / "grafico_saldo.png")
            plt.show()
            plt.close("all")  

        elif opcion == "0":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida. Por favor, elija una opción del 0 al 8.")


if __name__ == "__main__":
    main()