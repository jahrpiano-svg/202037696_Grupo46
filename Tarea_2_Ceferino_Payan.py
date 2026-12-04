

def MonitoreoTQ():
    
    monitoreo = True
    nivel = 5
    ciclo = 0
    sp_ciclos = 100 #cantidad de repeticiones del bucle

    while monitoreo and ciclo < sp_ciclos:

        print(f"\n--- Ciclo {ciclo + 1}| nivel actual: {nivel}% ---")

        if nivel == 0 or nivel == 100:
            print("ERROR: Falla de lectura del sensor")
            monitoreo = False
        
        elif nivel > 85:
            print("Control: Bomba apagada - Tanque lleno")
            nivel -= 4
        
        elif nivel >= 15 and nivel <= 85:
            print("Control: Operación hidráulica normal")
            nivel += 2

        else:
            print("Control: Bomba encendida - Nivel bajo")
            nivel += 5

        ciclo += 1

        if ciclo >= sp_ciclos:
            print("\n --- Simulacion finalizada por limite de seguridad de ciclos ---")

        elif not monitoreo:
            print("\n --- Simulacion finalizada por falla de lectura del sensor ---")