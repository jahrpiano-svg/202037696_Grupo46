"""Simulación lógica del monitoreo de un banco de baterías de 24 V.

Los umbrales y las acciones corresponden al código de Tarea 2. Esta
simulación no controla ni valida un banco físico.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class BatteryResult:
    """Resumen reproducible de una corrida del simulador."""

    initial_voltage: float
    final_voltage: float
    cycles: int
    events: tuple[str, ...]
    stopped_by_overvoltage: bool


def monitor_battery(
    initial_voltage: float = 24.0, max_cycles: int = 20
) -> BatteryResult:
    """Simula las reglas de protección y devuelve el resultado de cada ciclo.

    Reglas heredadas: >30 V detiene por sobretensión; <21 V eleva 1 V;
    21-27.5 V aumenta 0.2 V; el intervalo restante reduce 1.5 V.
    """
    if max_cycles < 0:
        raise ValueError("max_cycles debe ser mayor o igual que cero")

    voltage = float(initial_voltage)
    events: list[str] = []
    stopped_by_overvoltage = False

    for _ in range(max_cycles):
        if voltage > 30:
            events.append("PELIGRO: Sobretensión extrema. Fusible abierto.")
            stopped_by_overvoltage = True
            break
        if voltage < 21:
            events.append("Protección: Desconexión de carga por descarga")
            voltage += 1.0
        elif 21 <= voltage <= 27.5:
            events.append("Protección: Sistema operativo en flotación")
            voltage += 0.2
        else:
            events.append("Protección: Disipador térmico activado")
            voltage -= 1.5

    return BatteryResult(
        initial_voltage=float(initial_voltage),
        final_voltage=voltage,
        cycles=len(events),
        events=tuple(events),
        stopped_by_overvoltage=stopped_by_overvoltage,
    )


def main() -> None:
    """Muestra una corrida de ejemplo en la terminal."""
    result = monitor_battery()
    for number, event in enumerate(result.events, start=1):
        print(f"Ciclo {number:02d}: {event}")
    print("Monitoreo finalizado.")
    print(f"Voltaje final: {result.final_voltage:.1f} V")


if __name__ == "__main__":
    main()
