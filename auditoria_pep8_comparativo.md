# Auditoría homogénea de estilo PEP 8

## Cuadro comparativo para la página 3

| Fragmentos integrados con problemas de estilo | Código final unificado y normalizado |
|---|---|
| **`auditoria_pep8.py` — función con mayúsculas y sangría inconsistente**<br><br><pre>def Presion_Gas():
    for lectura_num, presion, estado in simular_presion_gas():
            print(f"Lectura {lectura_num}: {presion:.1f} bar | {estado}")</pre> | **Nombre en `snake_case` y bloque con cuatro espacios**<br><br><pre>def run_gas_pressure():
    for lectura_num, presion, estado in simular_presion_gas():
        print(
            f"Lectura {lectura_num}: "
            f"{presion:.1f} bar | {estado}"
        )</pre> |
| **`battery_monitor.py` — firma y cierre difíciles de leer**<br><br><pre>def monitor_battery(
    initial_voltage: float = 24.0, max_cycles: int = 20) -> BatteryResult:
    ...
        stopped_by_overvoltage=stopped_by_overvoltage,)</pre> | **Parámetros y argumentos en líneas separadas**<br><br><pre>def monitor_battery(
    initial_voltage: float = 24.0,
    max_cycles: int = 20,
) -&gt; BatteryResult:
    ...
        stopped_by_overvoltage=stopped_by_overvoltage,
    )</pre> |
| **`Tarea_2_Ceferino_Payan.py` — nombre CamelCase y línea de más de 79 caracteres**<br><br><pre>def MonitoreoTQ():
    sp_ciclos = 100 #cantidad de repeticiones del bucle
    ...
            print("\n --- Simulacion finalizada por limite de seguridad de ciclos ---")</pre> | **Nombre descriptivo en `snake_case`, constante local descriptiva y salida breve**<br><br><pre>def monitor_tank() -&gt; None:
    max_cycles = 100
    ...
    if cycle &gt;= max_cycles:
        print("\nSimulación finalizada por límite de ciclos.")</pre> |
| **`main.py` — imports y llamadas con identificadores en mayúsculas**<br><br><pre>from auditoria_pep8 import Mpu, Presion_Gas
from battery_monitor import Monitoreo_Bateria
...
            Monitoreo_Bateria()</pre> | **Imports y llamadas consistentes en `snake_case`**<br><br><pre>from auditoria_pep8 import run_gas_pressure, run_mpu_menu
from battery_monitor import monitor_battery_menu
...
            monitor_battery_menu()</pre> |
| **`Tarea_3_Ceferino_Payan.py` — constante en mayúsculas usada dentro del menú**<br><br><pre>MAX_INTENTOS = 10
contador = 0
while contador &lt; MAX_INTENTOS:</pre> | **Variable local en `snake_case`**<br><br><pre>max_attempts = 10
contador = 0
while contador &lt; max_attempts:</pre> |

## Reglas verificadas

- Sangría de cuatro espacios, sin tabuladores.
- Funciones y variables locales con nombres `snake_case`.
- Líneas de código de hasta 79 caracteres.
- Separación visual entre funciones y argumentos multilínea con coma final.
- Nombres de funciones del menú alineados entre los módulos y `main.py`.

Los fragmentos de la columna izquierda reproducen los defectos encontrados;
la columna derecha muestra las correcciones aplicadas al código del proyecto.
