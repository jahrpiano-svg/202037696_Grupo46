"""Diccionario lógico y consulta segura de registros Phocos CIS-MPPT.

Las direcciones y valores se transcriben del documento Tarea 3. Se deben
contrastar con el datasheet exacto del equipo antes de usarse en hardware.
"""

from typing import Any


MPPT_REGISTERS: dict[str, dict[str, Any]] = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 85.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 20.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 1,
        "system_flag": False,
    },
}


def query_register(query: str) -> tuple[str, dict[str, Any]] | None:
    """Busca por dirección o etiqueta, sin modificar los datos."""
    normalized = query.strip().upper()
    if not normalized:
        return None

    address = normalized.lower()
    record = MPPT_REGISTERS.get(address)
    if record is not None:
        return address, record

    for address, data in MPPT_REGISTERS.items():
        if data["hardware_source"].upper() == normalized:
            return address, data
    return None


def render_register(query: str) -> str:
    """Devuelve texto de consulta apto para terminal o registro de prueba."""
    result = query_register(query)
    if result is None:
        addresses = ", ".join(MPPT_REGISTERS)
        return (
            f"Error: el registro solicitado no existe.\n"
            f"Registros disponibles: {addresses}."
        )

    address, data = result
    flag = data.get("system_flag")
    if flag is True:
        state = "ACTIVO / NORMAL"
    elif flag is False:
        state = "INACTIVO"
    else:
        state = "NO DEFINIDO"

    return "\n".join(
        [
            "========================================",
            " ESPECIFICACIONES DEL REGISTRO",
            "========================================",
            f"Dirección hexadecimal : {address}",
            "Origen del hardware   : "
            f"{data.get('hardware_source', 'No disponible')}",
            "Límite numérico       : "
            f"{data.get('max_safe_value', 'No disponible')}",
            f"Bandera del sistema   : {flag}",
            f"Estado interpretado   : {state}",
            "========================================",
        ]
    )


def run_phocos_menu() -> None:
    """Permite hasta diez consultas no vacías; SALIR termina de inmediato."""
    max_queries = 10
    count = 0
    print("CONTROLADOR SOLAR PHOCOS CIS-MPPT - consulta lógica")
    while count < max_queries:
        try:
            entry = input("Dirección, etiqueta (o SALIR): ").strip()
        except EOFError:
            print("\nEntrada cerrada; programa finalizado de forma segura.")
            break
        if entry.upper() == "SALIR":
            print("Programa finalizado por el usuario.")
            break
        if not entry:
            print("Error: debe ingresar una dirección o nombre.")
            continue
        count += 1
        print(render_register(entry))
        print(f"Consultas realizadas: {count}/{max_queries}")
    else:
        print("Se alcanzó el límite máximo de consultas.")


if __name__ == "__main__":
    run_phocos_menu()
