"""Punto de entrada que integra las dos actividades del RAC 3."""

from battery_monitor import main
from phocos_registers import phocos_main
from Tarea_2_Ceferino_Payan import MonitoreoTQ
from Tarea_3_Ceferino_Payan import Estado_Flujo



def main() -> None:
    """Presenta los módulos integrados en una sola aplicación de terminal."""
    while True:
        print("\nRAC 3 - Integración de módulos")
        print("1. Simular monitoreo del banco de baterías de 24 V")
        print("2. Consultar registro Phocos CIS-MPPT")
        print("3. Consultar estado de tanque")
        print("4. Consultar Estado de flujo")        
        print("0. Salir")
        option = input("Seleccione una opción: ").strip()
        if option == "1":
            main()
        elif option == "2":
            phocos_main()
        elif option == "3":
            MonitoreoTQ()
        elif option == "4":
            Estado_Flujo()                          
        elif option == "0":
            print("Aplicación finalizada.")
            return
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
