from simulador import Flota
from vehiculo import CocheElectrico, PatineteElectrico


def mostrar_menu() -> None:
    print("\n" + "=" * 45)
    print("SMART CITY: GESTIÓN DE FLOTA ELÉCTRICA")
    print("=" * 45)
    print("1. Listar estado de la flota")
    print("2. Registrar nuevo vehículo (Coche / Patinete)")
    print("3. Simular jornada urbana (desplazamiento general)")
    print("4. Recargar vehículos con batería crítica")
    print("5. Guardar estado en disco y Salir")


def main() -> None:
    flota = Flota()
    cargados = flota.cargar_de_archivo("flota.json")
    print(f"Sistema iniciado. {cargados} vehículos recuperados de flota.json")

    while True:
        mostrar_menu()
        opcion = input("\nSelecciona una opción (1-5): ")

        if opcion == "1":
            if not flota._vehiculos:
                print("No hay vehículos registrados en la flota.")
            else:
                for v in flota._vehiculos:
                    print(v.obtener_estado())

        elif opcion == "2":
            tipo = input("Tipo (1 = Coche, 2 = Patinete): ")
            matricula = input("Matrícula: ")
            modelo = input("Modelo: ")
            try:
                capacidad = float(input("Capacidad batería (kWh): "))
                if tipo == "1":
                    plazas = int(input("Número de plazas: "))
                    vehiculo = CocheElectrico(matricula, modelo, capacidad, plazas)
                elif tipo == "2":
                    vel_max = float(input("Velocidad máxima (km/h): "))
                    vehiculo = PatineteElectrico(matricula, modelo, capacidad, vel_max)
                else:
                    print("Tipo de vehículo no válido.")
                    continue
                flota.agregar_vehiculo(vehiculo)
                print("Vehículo registrado correctamente.")
            except ValueError as error:
                print(f"Error: {error}")

        elif opcion == "3":
            try:
                distancia = float(input("Distancia en km a recorrer: "))
                if distancia <= 0:
                    print("La distancia debe ser un número positivo.")
                    continue
                resultado = flota.simular_jornada(distancia)
                print(
                    f"Viajes completados: {resultado['exitosos']} | "
                    f"Fallidos: {resultado['fallidos']}"
                )
            except ValueError:
                print("Error: Introduce un número válido.")

        elif opcion == "4":
            recargados = flota.recargar_flota_critica()
            print(f"Vehículos recargados: {recargados}")

        elif opcion == "5":
            flota.guardar_en_archivo("flota.json")
            print("Cambios guardados correctamente. ¡Hasta pronto!")
            break

        else:
            print("Opción inválida. Introduce un número del 1 al 5.")


if __name__ == "__main__":
    main()
