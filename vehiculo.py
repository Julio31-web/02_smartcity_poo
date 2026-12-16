class Vehiculo:
    """Molde que representa un vehículo eléctrico en el simulador municipal."""

    def __init__(self, matricula: str, modelo: str, capacidad_kwh: float) -> None:
        self.matricula: str = matricula
        self.modelo: str = modelo
        self.capacidad_kwh: float = capacidad_kwh
        self._nivel_bateria: float = 100.0
        self._kilometros_totales: float = 0.0

    @property
    def nivel_bateria(self) -> float:
        return self._nivel_bateria

    @nivel_bateria.setter
    def nivel_bateria(self, nuevo_nivel: float) -> None:
        if nuevo_nivel < 0.0 or nuevo_nivel > 100.0:
            raise ValueError(
                f"Nivel de batería inválido: {nuevo_nivel}%. Debe estar entre 0 y 100."
            )
        self._nivel_bateria = nuevo_nivel

    @property
    def kilometros_totales(self) -> float:
        return self._kilometros_totales

    @kilometros_totales.setter
    def kilometros_totales(self, nuevos_km: float) -> None:
        if nuevos_km < self._kilometros_totales:
            raise ValueError("Los kilómetros no pueden disminuir (fraude de odómetro).")
        self._kilometros_totales = nuevos_km

    def conducir(self, distancia_km: float) -> bool:
        """Simula un trayecto urbano. Consume 0.15 kWh por cada km recorrido."""
        energia_necesaria = distancia_km * 0.15
        porcentaje_consumido = (energia_necesaria / self.capacidad_kwh) * 100.0

        if self._nivel_bateria >= porcentaje_consumido:
            self.nivel_bateria -= porcentaje_consumido
            self.kilometros_totales += distancia_km
            return True
        return False

    def recargar(self, energia_kwh: float) -> float:
        """Recarga energía en kWh sin superar el 100.0%."""
        porcentaje_sumado = (energia_kwh / self.capacidad_kwh) * 100.0
        nuevo_nivel = self._nivel_bateria + porcentaje_sumado
        if nuevo_nivel > 100.0:
            nuevo_nivel = 100.0
        self.nivel_bateria = nuevo_nivel
        return self._nivel_bateria

    def obtener_estado(self) -> str:
        """Devuelve una ficha legible con la telemetría del vehículo."""
        return (
            f"[{self.matricula}] {self.modelo} | "
            f"Batería: {self.nivel_bateria:.1f}% | "
            f"Total: {self.kilometros_totales} km"
        )

    def a_diccionario(self) -> dict:
        """Serializa los atributos base a un diccionario estándar."""
        return {
            "matricula": self.matricula,
            "modelo": self.modelo,
            "capacidad_kwh": self.capacidad_kwh,
            "nivel_bateria": self.nivel_bateria,
            "kilometros_totales": self.kilometros_totales,
        }


class CocheElectrico(Vehiculo):
    """Subclase que representa un automóvil eléctrico de pasajeros."""

    def __init__(
        self, matricula: str, modelo: str, capacidad_kwh: float, plazas: int = 5
    ) -> None:
        super().__init__(matricula, modelo, capacidad_kwh)
        self.plazas: int = plazas

    def obtener_estado(self) -> str:
        estado_base = super().obtener_estado()
        return f"{estado_base} | Plazas: {self.plazas}"

    def a_diccionario(self) -> dict:
        datos = super().a_diccionario()
        datos["tipo"] = "coche"
        datos["plazas"] = self.plazas
        return datos


class PatineteElectrico(Vehiculo):
    """Subclase que representa un patinete eléctrico urbano."""

    def __init__(
        self,
        matricula: str,
        modelo: str,
        capacidad_kwh: float,
        velocidad_maxima_kmh: float = 25.0,
    ) -> None:
        super().__init__(matricula, modelo, capacidad_kwh)
        if velocidad_maxima_kmh > 25.0:
            raise ValueError("La velocidad máxima legal en ciudad es 25 km/h.")
        self.velocidad_maxima_kmh: float = velocidad_maxima_kmh

    def conducir(self, distancia_km: float) -> bool:
        """Simula un trayecto urbano consumiendo 0.02 kWh por km recorrido."""
        energia_necesaria = distancia_km * 0.02
        porcentaje_consumido = (energia_necesaria / self.capacidad_kwh) * 100.0

        if self._nivel_bateria >= porcentaje_consumido:
            self.nivel_bateria -= porcentaje_consumido
            self.kilometros_totales += distancia_km
            return True
        return False

    def obtener_estado(self) -> str:
        estado_base = super().obtener_estado()
        return f"{estado_base} | Vel. Máx: {self.velocidad_maxima_kmh} km/h"

    def a_diccionario(self) -> dict:
        datos = super().a_diccionario()
        datos["tipo"] = "patinete"
        datos["velocidad_maxima_kmh"] = self.velocidad_maxima_kmh
        return datos
