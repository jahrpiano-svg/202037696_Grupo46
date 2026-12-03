"""Punto de entrada que integra las dos actividades del RAC 3."""

from rac3.battery_monitor import main as battery_main
from rac3.phocos_registers import main as phocos_main


def main() -> None:
    """Presenta los módulos integrados en una sola aplicación de terminal."""
    while True:
        print("\nRAC 3 - Integración de módulos")
        print("1. Simular monitoreo del banco de baterías de 24 V")
        print("2. Consultar registro Phocos CIS-MPPT")
        print("0. Salir")
        option = input("Seleccione una opción: ").strip()
        if option == "1":
            battery_main()
        elif option == "2":
            phocos_main()
        elif option == "0":
            print("Aplicación finalizada.")
            return
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
