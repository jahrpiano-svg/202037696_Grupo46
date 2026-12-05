"""Punto de entrada que integra las dos actividades del RAC 3."""
from auditoria_pep8 import Mpu, Presion_Gas
from battery_monitor import Monitoreo_Bateria
from phocos_registers import Phocos
from Tarea_2_Ceferino_Payan import MonitoreoTQ
from Tarea_3_Ceferino_Payan import Estado_Flujo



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
            Monitoreo_Bateria()
        elif option == "2":
            Phocos()
        elif option == "3":
            MonitoreoTQ()
        elif option == "4":
            Estado_Flujo()
        elif option == "5":
            Presion_Gas()
        elif option == "6":
            Mpu()                                          
        elif option == "0":
            print("Aplicación finalizada.")
            return
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()
