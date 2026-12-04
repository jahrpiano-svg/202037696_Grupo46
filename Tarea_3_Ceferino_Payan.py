# TAREA 3: ESCENARIO 3 (TUF-2000M)

# mapa de memoria Modbus
modbus_tuf = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

def Estado_Flujo():

    print(" Medidor de Flujo Ultrasónico para Hidrocarburos (TUF-2000M)")

    # Control numérico para limitar los intentos de consulta
    MAX_INTENTOS = 10
    contador = 0

    while contador < MAX_INTENTOS:
        contador += 1

        print(f"\nCONSULTA {contador} DE {MAX_INTENTOS}")

        direccion = input(
            "Ingrese la dirección hexadecimal del registro "
            "(ej. 0x01, 0x03, 0x09) o 'salir': "
        ).strip()

        # Salir 
        if direccion.lower() == "salir":
            print("Consulta finalizada.")
            break

        
        registro = modbus_tuf.get(direccion)

        if registro:
            print(f"\nREGISTRO ENCONTRADO EN MEMORIA ({direccion}):")
            print(f" • Unidad de medida (unit): {registro.get('unit', 'N/A')}")
            print(
                f" • Factor de escala (multiplier): "
                f"{registro.get('multiplier', 'N/A')}"
            )
            print(
                f" • Tipo de registro Modbus: "
                f"{registro.get('modbus_type', 'N/A')}"
            )

        else:
            print(
                f"\nERROR DE ACCESO: La dirección '{direccion}' "
                "no existe direccion."
            )
            print(
                "Verifique la hoja de especificaciones técnicas del sensor."
            )

    if contador >= MAX_INTENTOS:
        print(
            "\nSe ha alcanzado el límite máximo de consultas"
        )

if __name__ == "__main__":
    Estado_Flujo()
