"""FILTRO 5 · GUIADO — Columna nueva, elegir columnas y ordenar

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Cree la columna "Saldo": nacimientos menos defunciones.
  3. saldo_bajo: con loc, filas con Saldo menor que 30000 y solo las columnas "Año" y "Saldo".
  4. ordenados: datos ordenados por "Saldo" de menor a mayor.
  5. Muestre saldo_bajo y las primeras 5 filas de ordenados.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g5
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd
from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

datos["Saldo"] = datos["Nacimientos"] - datos["Defunciones"]

saldo_bajo = datos.loc[
    datos["Saldo"] < 30000, ["Año", "Saldo"]
]

ordenados = datos.sort_values("Saldo", ascending=True)

print("Años con saldo menor a 30000:")
print(saldo_bajo)

print("Primeros 5 registros ordenados:")
print(ordenados.head(5))

# EXPLICO:
# Creé una columna llamada Saldo restando las defunciones
# a los nacimientos de cada año.
# Utilicé loc para seleccionar filas y columnas específicas.
# Con sort_values ordené los datos de menor a mayor.

