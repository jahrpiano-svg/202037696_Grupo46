"""Punto de entrada que integra las dos actividades del RAC 3."""
from auditoria_pep8 import run_gas_pressure, run_mpu_menu
from battery_monitor import monitor_battery_menu
from phocos_registers import run_phocos_menu
from Tarea_2_Ceferino_Payan import monitor_tank
from Tarea_3_Ceferino_Payan import monitor_flow

def main() -> None:
    """Presenta los módulos integrados en una sola aplicación de terminal."""
    while True:
        print("\nRAC 3 - Integración de módulos")
        print("1. Simular monitoreo del banco de baterías de 24 V")
        print("2. Consultar registro Phocos CIS-MPPT")
        print("3. Consultar estado de tanque")
        print("4. Consultar Registros sensor de flujo")
        print("5. Consultar Estado Presion de gas")
        print("6. Consultar registros MPU")
        print("0. Salir")
        option = input("Seleccione una opción: ").strip()
        if option == "1":
            monitor_battery_menu()
        elif option == "2":
            run_phocos_menu()
        elif option == "3":
            monitor_tank()
        elif option == "4":
            monitor_flow()
        elif option == "5":
            run_gas_pressure()
        elif option == "6":
            run_mpu_menu()
        elif option == "0":
            print("Aplicación finalizada.")
            return
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
