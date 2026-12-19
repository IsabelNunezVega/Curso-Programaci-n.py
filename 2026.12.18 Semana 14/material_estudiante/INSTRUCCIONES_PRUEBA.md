# Semana 14 — Prueba práctica de cierre (10 %): la electricidad de Costa Rica

**Profesor: Andrés Mena Abarca · Individual · asincrónica · una sola prueba: cinco archivos de código y un Word organizado por esos mismos archivos**

Con datos reales de las plantas eléctricas del país (ARESEP, 2019 a 2025) demostramos lo que aprendimos en el curso.
La prueba cambia según **el último dígito de nuestra cédula**: nuestro año, nuestra fuente y nuestra planta se usan en todo el trabajo.

**Tiempo:** unas 3 horas. Nosotros decidimos cómo repartirlas dentro de la ventana de entrega.

## Cómo se trabaja (un archivo a la vez)
1. Abrimos `Plantilla_Entrega_Prueba_Semana_14.docx` y llenamos la sección 1 con nuestro dígito.
2. Escribimos el código de un archivo, lo probamos y **llenamos de inmediato su casilla del Word** (sección 2). Cuando una pregunta tiene incisos a), b), c)…, respondemos cada inciso en su propia casilla.
3. Seguimos con el siguiente archivo. El orden sugerido es el del árbol de abajo, porque `analisis.py`, `graficos.py` y `app.py` usan la tabla de `datos.py`. Si nos atascamos, pasamos al otro y volvemos: si nuestro `datos.py` no funciona, igual se revisan los demás.
4. Al final, hacemos la defensa escrita (sección 3) y reunimos las evidencias.

```text
material_estudiante/
├── INSTRUCCIONES_PRUEBA.md
├── Plantilla_Entrega_Prueba_Semana_14.docx
├── comprobar.py
└── examen/
    ├── fundamentos.py   requisitos 1 y 2        (Word 2.1)
    ├── datos.py         requisito 3             (Word 2.2)
    ├── analisis.py      requisitos 4 y 5        (Word 2.3)
    ├── graficos.py      requisito 6             (Word 2.4)
    ├── app.py           requisito 7             (Word 2.5)
    ├── generacion_electrica_cr.csv
    └── FUENTE_DATOS.md
```

## Los datos
`generacion_electrica_cr.csv`: 4553 filas. **Una fila es una planta en un mes.**

| Columna | Qué es |
|---|---|
| `Empresa` | Empresa que opera la planta (ICE, CNFL, JASEC, ESPH, cooperativas) |
| `Año`, `Mes` | Año (2019 a 2025) y mes (1 a 12). **`Año` e `Hídrica` llevan tilde: las escribimos igual.** |
| `Planta` | Nombre de la planta |
| `Fuente` | Hídrica, Geotérmica, Eólica, Solar o Combustibles fósiles |
| `Energia_Punta`, `Energia_Valle`, `Energia_Noche` | Energía producida en cada periodo del día, **en kWh** |

Fuente: ARESEP, datos abiertos (ver `examen/FUENTE_DATOS.md`). Los datos fueron depurados por el docente.

## Valor de la prueba
| Qué | Valor |
|---|---:|
| Requisitos 1 a 7: código (se revisa con otros datos) | 7 % |
| Requisito 8: hoja de ruta del Word (secciones 1 y 2) | 1,5 % |
| Requisito 9: defensa escrita (sección 3) | 1,5 % |

## Reglas
- **Toda la prueba es sin inteligencia artificial.** Podemos usar la infografía de la semana 13, nuestros proyectos anteriores y la documentación oficial.
- El profesor prueba nuestro código con **otros datos**: los resultados escritos a mano no sirven.
- En el Word, **cada cifra sale de nuestro propio código** y anotamos cómo la obtuvimos.
- La prueba tiene controles de integridad. Una alerta **no es una sanción**: nos lleva a unas preguntas de seguimiento por escrito sobre nuestro código.
- `comprobar.py` solo revisa que los archivos abran y tengan las funciones, y cuántas casillas del Word faltan. **No** dice si están bien: probamos cada función nosotros mismos.
- Si nuestro `datos.py` no funciona, los requisitos 4 a 7 se revisan igual: solo perdemos el requisito 3.
- Las dudas de las instrucciones las escribimos en el foro de e-CC+. No se resuelven dudas del código.

## Cómo se ejecuta
| Qué | Comando |
|---|---|
| Un archivo | `python examen/datos.py` (o el que esté trabajando) |
| El programa completo | `python examen/app.py` |
| Revisar avance | `python comprobar.py` (al empezar debe decir 0 de 5) |

## Qué se entrega (en e-CC+, antes del cierre)
Entregamos un solo `.zip` llamado `Apellido_Nombre_Prueba14.zip` con: la carpeta `examen/` completa, la plantilla Word llena,
la imagen `grafico_anios.png` de **nuestra fuente** y la captura de la terminal con la opción 2 de nuestra app y el año 2024.

---

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
