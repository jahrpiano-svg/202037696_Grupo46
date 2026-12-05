REGISTROS_MPU6050 = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x00,
        "sampling_rate": 100,
    },
}


def simular_presion_gas(presion_inicial=1.5, lecturas_max=10):
    presion = float(presion_inicial)
    registros = []
    for paso in range(lecturas_max):
        lectura_num = paso + 1
        if presion >= 6.0:
            estado = "CRITICO: Ruptura inminente. Abortar."
            registros.append((lectura_num, round(presion, 2), estado))
            break
        if presion < 2.0:
            presion += 0.5
            estado = "Accion: Inyectando presion a la red"
        elif presion <= 4.5:
            presion += 0.1
            estado = "Accion: Flujo nominal estabilizado"
        else:
            presion -= 0.8
            estado = "Accion: Purga de emergencia abierta"
        registros.append((lectura_num, round(presion, 2), estado))
    return registros


def obtener_registro_mpu(direccion_hex):
    clave = direccion_hex.strip()
    if clave.lower().startswith("0x"):
        clave = "0x" + clave[2:].upper()
    return REGISTROS_MPU6050.get(clave)


def consultar_mpu_con_limite(max_intentos=10):
    intentos = 0
    while intentos < max_intentos:
        entrada = input("Direccion hex (ej. 0x3B) o 'salir': ").strip()
        if entrada.lower() == "salir":
            break
        intentos += 1
        datos = obtener_registro_mpu(entrada)
        if datos is None:
            print(f"Aviso: registro '{entrada}' no encontrado.")
            continue
        print(f"Registro {entrada.strip()}:")
        for campo, valor in datos.items():
            print(f"  {campo}: {valor}")


def run_mpu_menu():
    consultar_mpu_con_limite()


def run_gas_pressure():
    for lectura_num, presion, estado in simular_presion_gas():
        print(f"Lectura {lectura_num}: {presion:.1f} bar | {estado}")

if __name__ == "__main__":
    run_mpu_menu()
