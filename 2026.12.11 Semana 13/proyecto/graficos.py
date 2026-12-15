"""PROYECTO · PARTE 3 — graficos.py: mostrar las respuestas
Cada función RECIBE la tabla, DIBUJA, GUARDA la imagen en "archivo" y DEVUELVE los ejes
(lo que devuelve el método plot de la tabla).
Dentro de las funciones: no use input ni muestre la ventana; eso lo hace app.py.

ANTES DE EMPEZAR
  - Importe pyplot de matplotlib con el alias plt.
  - Importe filtrar_periodo desde analisis: no vuelva a escribir el filtro.

FUNCIÓN GUIADA
  1. graficar_tendencia(datos, archivo)
       - Dibuje un gráfico de LÍNEAS con "Nacimientos" y "Defunciones" según "Año".
       - Póngale título, rótulo al eje X y rótulo al eje Y.
       - Ajuste el diseño para que no se corten los rótulos.
       - Guarde la imagen en archivo y devuelva los ejes.

RETOS
  2. graficar_periodo(datos, inicio, fin, archivo)
       - Igual que el anterior, pero solo con los años entre inicio y fin.
       - Obtenga esos años con su función filtrar_periodo.
       - El título debe mostrar los dos años (por ejemplo, con una f-string).

  3. graficar_saldo(datos, inicio, fin, archivo)
       - Gráfico de BARRAS de la columna "Saldo", una barra por año del periodo.
       - Con título y rótulo en el eje Y. Sin leyenda.

PRUEBAS
  4. Al final, dentro de  if __name__ == "__main__":
       - Pida la tabla a datos.py (importe preparar_datos). Si es None, no siga.
       - Llame a las tres funciones y abra las imágenes que se guardaron.

Ejecute:  python proyecto/graficos.py
Compruebe: python verificar.py graficos

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

# Escriba TODO su código debajo de esta línea

import matplotlib.pyplot as plt

def graficar_tendencias(df):
    serie_x = "Año"
    filter = ["Nacimientos", "Defunciones"]
    grafico = df.plot(x = serie_x, y = filter,
                title = "Nacimientos y Defunciones en Costa Rica",
                xlabel = "Año", ylabel = "Cantidad",
                figsize = (10,6))
    return grafico


if __name__ == "__main__":
    from datos import preparar_datos
    df = preparar_datos()
    graficar_tendencias(df)
    plt.show()