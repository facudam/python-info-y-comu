import math

while True:

    print("\n====================================")
    print(" SIMULADOR DE ENLACES SATELITALES")
    print("====================================")
    print("1 - Calcular pérdidas sin transpondedor")
    print("2 - Calcular pérdidas con transpondedor")
    print("3 - Salir")

    opcion = input("\nSeleccione una opción: ")

    if opcion == "1":

        print("\n--- ENLACE SIN TRANSPONDEDOR ---")

        distancia = float(input("Distancia al satélite (km): "))
        frecuencia = float(input("Frecuencia (GHz): "))
        pire = float(input("PIRE del transmisor (dBW): "))

        pel = 92.45 + 20 * math.log10(frecuencia) + \
              20 * math.log10(distancia)

        potencia = pire - pel

        print("\nRESULTADOS")
        print(f"Pérdidas por espacio libre: {pel:.2f} dB")
        print(f"Potencia recibida: {potencia:.2f} dBW")

    elif opcion == "2":

        print("\n--- ENLACE CON TRANSPONDEDOR ---")

        distancia = float(input("Distancia al satélite (km): "))
        frecuencia = float(input("Frecuencia (GHz): "))
        pire = float(input("PIRE del transmisor (dBW): "))
        ganancia = float(input("Ganancia del transpondedor (dB): "))

        pel = 92.45 + 20 * math.log10(frecuencia) + \
              20 * math.log10(distancia)

        potencia = pire + ganancia - pel

        print("\nRESULTADOS")
        print(f"Pérdidas por espacio libre: {pel:.2f} dB")
        print(f"Ganancia del transpondedor: {ganancia:.2f} dB")
        print(f"Potencia recibida: {potencia:.2f} dBW")

    elif opcion == "3":

        print("\nPrograma finalizado.")
        break

    else:
        print("\nOpción inválida.")