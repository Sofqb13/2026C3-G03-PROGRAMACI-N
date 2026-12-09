"""PROYECTO · PARTE 2 — analisis.py: responder preguntas
Cada función RECIBE la tabla por parámetro y DEVUELVE con return. No use print ni input
dentro de ellas, ni lea el CSV aquí.

  GUIADA
  filtrar_periodo(datos, inicio, fin)
      Registros con año entre inicio y fin (incluidos).

  RETOS
  anios_saldo_menor(datos, limite)
      La tabla ya trae la columna "Saldo". Devuelve las filas con Saldo menor que limite,
      solo con las columnas "Año" y "Saldo".

  resumen(datos)
      Devuelve un diccionario con estas claves exactas:
      "anios" (cantidad de registros), "total_nacimientos",
      "total_defunciones", "promedio_nacimientos"

  anio_mayor(datos, columna)
      Devuelve una tupla (año, valor) del registro con el valor más alto en esa columna.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Al final, dentro de  if __name__ == "__main__":  pruebe sus funciones.

Compruebe: python verificar.py analisis
"""

# Escriba TODO su código debajo de esta línea

from pathlib import Path
from datos import cargar_datos, agregar_saldo

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"


def filtrar_periodo(datos, inicio, fin):
    return datos[datos["Año"].between(inicio, fin)]


def anios_saldo_menor(datos, limite):
    return datos.loc[
        datos["Saldo"] < limite, ["Año", "Saldo"]
    ]


def resumen(datos):
    return {
        "anios": len(datos),
        "total_nacimientos": datos["Nacimientos"].sum(),
        "total_defunciones": datos["Defunciones"].sum(),
        "promedio_nacimientos": datos["Nacimientos"].mean()
    }


def anio_mayor(datos, columna):
    indice = datos[columna].idxmax()

    anio = datos.loc[indice, "Año"]
    valor = datos.loc[indice, columna]

    return (anio, valor)


if __name__ == "__main__":
    datos = cargar_datos(RUTA)

    if datos is not None:
        datos = agregar_saldo(datos)

        print("Periodo:")
        print(filtrar_periodo(datos, 2000, 2010))

        print("Saldo menor:")
        print(anios_saldo_menor(datos, 30000))

        print("Resumen:")
        print(resumen(datos))

        print("Año con más nacimientos:")
        print(anio_mayor(datos, "Nacimientos"))


# EXPLICO:
# Aprendí a crear funciones que reciben datos y devuelven
# resultados mediante return.
# Utilicé filtros para seleccionar periodos y saldos.
# Creé un diccionario para guardar el resumen de los datos.
# Con idxmax encontré la ubicación del valor más alto.

