import json
from vehiculo import CocheElectrico, PatineteElectrico, Vehiculo


class Flota:
    """Gestiona el parque móvil de la ciudad."""

    def __init__(self) -> None:
        self._vehiculos: list[Vehiculo] = []

    def agregar_vehiculo(self, vehiculo: Vehiculo) -> None:
        for v in self._vehiculos:
            if v.matricula == vehiculo.matricula:
                raise ValueError(f"Ya existe un vehículo con matrícula {vehiculo.matricula}")
        self._vehiculos.append(vehiculo)

    def simular_jornada(self, distancia_km: float) -> dict:
        total_ok = 0
        total_fallos = 0
        for v in self._vehiculos:
            if v.conducir(distancia_km):
                total_ok += 1
            else:
                total_fallos += 1
        return {"exitosos": total_ok, "fallidos": total_fallos}

    def recargar_flota_critica(
        self, umbral_bateria: float = 20.0, kwh_carga: float = 15.0
    ) -> int:
        recargados = 0
        for v in self._vehiculos:
            if v.nivel_bateria <= umbral_bateria:
                v.recargar(kwh_carga)
                recargados += 1
        return recargados

    def guardar_en_archivo(self, ruta: str = "flota.json") -> None:
        lista_datos = [v.a_diccionario() for v in self._vehiculos]
        with open(ruta, mode="w", encoding="utf-8") as archivo:
            json.dump(lista_datos, archivo, indent=4)

    def cargar_de_archivo(self, ruta: str = "flota.json") -> int:
        try:
            with open(ruta, mode="r", encoding="utf-8") as archivo:
                lista_datos = json.load(archivo)
        except FileNotFoundError:
            print("Archivo no encontrado. Se parte de una flota vacía.")
            return 0
        except json.JSONDecodeError:
            print("Archivo JSON corrupto. Se parte de una flota vacía.")
            return 0

        self._vehiculos.clear()
        for d in lista_datos:
            if d.get("tipo") == "coche":
                v = CocheElectrico(
                    d["matricula"], d["modelo"], d["capacidad_kwh"], d["plazas"]
                )
            elif d.get("tipo") == "patinete":
                v = PatineteElectrico(
                    d["matricula"],
                    d["modelo"],
                    d["capacidad_kwh"],
                    d["velocidad_maxima_kmh"],
                )
            else:
                v = Vehiculo(d["matricula"], d["modelo"], d["capacidad_kwh"])

            v.nivel_bateria = d["nivel_bateria"]
            v.kilometros_totales = d["kilometros_totales"]
            self._vehiculos.append(v)

        return len(self._vehiculos)
