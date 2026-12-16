from vehiculo import Vehiculo


class EstacionRecarga:
    """Estación inteligente de recarga con cola FIFO y balanceo dinámico."""

    def __init__(
        self, nombre: str, potencia_maxima_kw: float, num_conectores: int
    ) -> None:
        self.nombre: str = nombre
        self.potencia_maxima_kw: float = potencia_maxima_kw
        self.num_conectores: int = num_conectores
        self.conectados: list[Vehiculo] = []
        self.cola_espera: list[Vehiculo] = []

    def solicitar_carga(self, vehiculo: Vehiculo) -> None:
        if len(self.conectados) < self.num_conectores:
            self.conectados.append(vehiculo)
            print(f"{vehiculo.matricula} conectado en {self.nombre}.")
        else:
            self.cola_espera.append(vehiculo)
            print(
                f"Conectores llenos. {vehiculo.matricula} en cola de espera "
                f"(posición {len(self.cola_espera)})."
            )

    def suministrar_ciclo(self, horas: float = 0.5) -> None:
        if not self.conectados:
            return

        potencia_por_vehiculo = self.potencia_maxima_kw / len(self.conectados)
        energia_kwh = potencia_por_vehiculo * horas

        terminados = []
        for v in self.conectados:
            v.recargar(energia_kwh)
            if v.nivel_bateria >= 100.0:
                terminados.append(v)

        for v in terminados:
            self.conectados.remove(v)
            print(f"{v.matricula} cargado al 100% y desconectado.")
            if self.cola_espera:
                siguiente = self.cola_espera.pop(0)
                self.conectados.append(siguiente)
                print(f"{siguiente.matricula} pasa de la cola a cargar.")
