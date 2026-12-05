

def monitor_tank() -> None:
    """Simula el control de nivel durante un máximo de 100 ciclos."""
    monitoring = True
    level = 5
    cycle = 0
    max_cycles = 100

    while monitoring and cycle < max_cycles:
        print(f"\n--- Ciclo {cycle + 1} | nivel actual: {level}% ---")

        if level in (0, 100):
            print("ERROR: Falla de lectura del sensor")
            monitoring = False
        elif level > 85:
            print("Control: Bomba apagada - Tanque lleno")
            level -= 4
        elif 15 <= level <= 85:
            print("Control: Operación hidráulica normal")
            level += 2
        else:
            print("Control: Bomba encendida - Nivel bajo")
            level += 5

        cycle += 1

    if cycle >= max_cycles:
        print("\nSimulación finalizada por límite de ciclos.")
    elif not monitoring:
        print("\nSimulación finalizada por falla del sensor.")
