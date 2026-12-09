"""PROYECTO · PARTE 1 (GUIADA) — datos.py: cargar y preparar
Este módulo SOLO lee y prepara datos. No usa menú ni input.

  cargar_datos(ruta)
      Con try/except: devuelve el DataFrame del archivo.
      Si el archivo no existe (FileNotFoundError), muestra un mensaje y devuelve None.

  agregar_saldo(datos)
      Devuelve una COPIA de datos con la columna "Saldo" (nacimientos - defunciones).
      La tabla original no debe cambiar.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Al final, dentro de  if __name__ == "__main__":  pruebe ambas funciones.

Compruebe: python verificar.py datos
"""

# Escriba TODO su código debajo de esta línea

import pandas as pd
from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"


def cargar_datos(ruta):
    try:
        datos = pd.read_csv(ruta)
        return datos

    except FileNotFoundError:
        print("Error: no se encontró el archivo CSV.")
        return None


def agregar_saldo(datos):
    nueva_tabla = datos.copy()

    nueva_tabla["Saldo"] = (
        nueva_tabla["Nacimientos"] -
        nueva_tabla["Defunciones"]
    )

    return nueva_tabla


if __name__ == "__main__":
    datos = cargar_datos(RUTA)

    if datos is not None:
        print(datos.head())

        datos_con_saldo = agregar_saldo(datos)

        print(datos_con_saldo.head())


# EXPLICO:
# Aprendí a crear funciones para cargar y preparar datos.
# Utilicé try y except para manejar el error de un archivo
# que no existe y evitar que el programa se detenga.
# Utilicé copy para agregar el saldo sin modificar
# la tabla original.

