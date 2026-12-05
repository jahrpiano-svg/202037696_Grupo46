# RAC 3 - Integración de Tareas 2 y 3

Proyecto del curso **Lenguajes Interpretados (202037696)**. Integra la simulación lógica del banco de baterías de 24 V y el diccionario de consulta de registros Phocos CIS-MPPT

## Integrantes y trazabilidad

- Integrante con fuente individual disponible: Jorge Alexander Hernández Rojas.
- Integrantes adicionales: **[Ceferino Payan Salazar; Esteban Alejandro Imbachi Castellanos]**.

## Estructura actual

```text
main.py
battery_monitor.py
phocos_registers.py
auditoria_pep8.py
Tarea_2_Ceferino_Payan.py
Tarea_3_Ceferino_Payan.py
benchmark.py
auditoria_pep8_comparativo.md
```

## Ejecución

Requiere Python 3.10 o posterior. Desde esta carpeta:

```text
python main.py
```

Pruebas (Windows PowerShell):

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
```

Pruebas (Linux/macOS):

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
```

El comparativo de estilo PEP 8 para el informe está en
`auditoria_pep8_comparativo.md`.

Medición reproducible de CPU (desde la carpeta del proyecto):

```powershell
$env:PYTHONPATH = "src"
python benchmark.py
```
