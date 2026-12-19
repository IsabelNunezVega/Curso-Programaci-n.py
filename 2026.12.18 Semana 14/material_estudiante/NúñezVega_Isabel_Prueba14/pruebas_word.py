from analisis import planta_record
from datos import preparar_datos
from graficos import graficar_por_anio

tabla = preparar_datos()
col_anio = "Año" if "Año" in tabla.columns else "Anio"

print("Récord 2023:", planta_record(tabla, 2023))

sub = tabla[(tabla[col_anio] == 2023) & (tabla["Planta"] == "Huacas")]
print(sub)
print("Suma Huacas 2023 (kWh):", sub["Energia_Total"].sum())

graficar_por_anio(tabla, "grafico_solar_2023.png", fuente="Solar")