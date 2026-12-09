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

  4. Llame a main() dentro de  if __name__ == "__main__":

Ejecute:  python proyecto/app.py
Compruebe: python verificar.py app

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

# Escriba TODO su código debajo de esta línea

from pathlib import Path

import matplotlib.pyplot as plt

from datos import preparar_datos

from analisis import (
    filtrar_periodo,
    anios_saldo_menor,
    resumen,
    anio_mayor,
    mi_pregunta
)

from graficos import (
    graficar_tendencia,
    graficar_periodo,
    graficar_saldo
)

CARPETA = Path(__file__).parent


def main():
    datos = preparar_datos()

    if datos is None:
        return

    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1. Resumen general")
        print("2. Ver un periodo")
        print("3. Años con saldo menor que un límite")
        print("4. Año récord de nacimientos y defunciones")
        print("5. Mi pregunta")
        print("6. Gráfico de tendencia")
        print("7. Gráfico de un periodo")
        print("8. Barras del saldo de un periodo")
        print("0. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion == 1:
                reporte = resumen(datos)

                print("Cantidad de años:", reporte["anios"])
                print("Total de nacimientos:",
                      reporte["total_nacimientos"])
                print("Total de defunciones:",
                      reporte["total_defunciones"])
                print("Promedio de nacimientos:",
                      reporte["promedio_nacimientos"])

            elif opcion == 2:
                inicio = int(input("Año inicial: "))
                fin = int(input("Año final: "))

                print(filtrar_periodo(datos, inicio, fin))

            elif opcion == 3:
                limite = int(input("Ingrese el límite: "))

                print(anios_saldo_menor(datos, limite))

            elif opcion == 4:
                print("Récord de nacimientos:")
                print(anio_mayor(datos, "Nacimientos"))

                print("Récord de defunciones:")
                print(anio_mayor(datos, "Defunciones"))

            elif opcion == 5:
                print(mi_pregunta.__doc__)
                print("Respuesta:", mi_pregunta(datos))

            elif opcion == 6:
                graficar_tendencia(
                    datos, CARPETA / "grafico.png"
                )

                plt.show()

            elif opcion == 7:
                inicio = int(input("Año inicial: "))
                fin = int(input("Año final: "))

                graficar_periodo(
                    datos, inicio, fin,
                    CARPETA / "grafico_periodo.png"
                )

                plt.show()

            elif opcion == 8:
                inicio = int(input("Año inicial: "))
                fin = int(input("Año final: "))

                graficar_saldo(
                    datos, inicio, fin,
                    CARPETA / "grafico_saldo.png"
                )

                plt.show()

            elif opcion == 0:
                print("Programa finalizado.")
                break

            else:
                print("Opción no válida.")

        except ValueError:
            print("Error: debe ingresar un número válido.")


if __name__ == "__main__":
    main()


# EXPLICO:
# Aprendí a conectar diferentes archivos en un programa.
# El menú permite elegir las funciones que quiero ejecutar.
# Utilicé try y except para evitar que el programa se cierre
# cuando una persona escribe un valor incorrecto.
