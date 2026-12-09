"""FILTRO 3 · GUIADO — Filtrar con UNA condición

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Muestre la condición datos["Año"] >= 2010 sola. Observe: salen True y False.
  3. Use esa condición dentro de datos[...] y guárdela en desde_2010.
  4. Guarde en muchos_nacimientos los años con más de 80000 nacimientos.
  5. Muestre ambas tablas y cuántas filas tiene cada una.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g3
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd
from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

print(datos["Año"] >= 2010)

desde_2010 = datos[datos["Año"] >= 2010]

muchos_nacimientos = datos[datos["Nacimientos"] > 80000]

print("Registros desde 2010:")
print(desde_2010)
print("Cantidad de filas:", len(desde_2010))

print("Años con más de 80000 nacimientos:")
print(muchos_nacimientos)
print("Cantidad de filas:", len(muchos_nacimientos))

# EXPLICO:
# Aprendí que una condición devuelve valores True y False.
# Al colocar la condición dentro de los corchetes,
# obtengo únicamente las filas que cumplen esa condición.
# Con len puedo contar la cantidad de filas obtenidas.

