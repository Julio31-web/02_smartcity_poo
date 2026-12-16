from estacion import EstacionRecarga
from vehiculo import CocheElectrico, PatineteElectrico

estacion = EstacionRecarga("Estacion Centro", 50.0, 2)

c1 = CocheElectrico("1111-AAA", "Coche-1", 40.0)
c2 = CocheElectrico("2222-BBB", "Coche-2", 50.0)
p1 = PatineteElectrico("PAT-01", "Patin-1", 0.5)

c1.conducir(100.0)  # Baja batería
c2.conducir(150.0)  # Baja batería
p1.conducir(10.0)   # Baja batería

estacion.solicitar_carga(c1)
estacion.solicitar_carga(c2)
estacion.solicitar_carga(p1)  # Pasa a cola

estacion.suministrar_ciclo(0.5)
estacion.suministrar_ciclo(0.5)
estacion.suministrar_ciclo(0.5)
