# RAC 3 - Integración de Tareas 2 y 3

Proyecto del curso **Lenguajes Interpretados (202037696)**. Integra la simulación lógica del banco de baterías de 24 V y el diccionario de consulta de registros Phocos CIS-MPPT

## Integrantes y trazabilidad

- Integrante con fuente individual disponible: Jorge Alexander Hernández Rojas.
- Integrantes adicionales: **[Ceferino Payan Salazar; Esteban Alejandro Imbachi Castellanos]**.

## Estructura

```text
src/
  main.py
  rac3/
    battery_monitor.py
    phocos_registers.py
tests/
  test_rac3.py
tools/
  benchmark.py
docs/
  articulo_metodologia.md
  evidencias_pendientes.md
```

## Ejecución

Requiere Python 3.10 o posterior. Desde esta carpeta:

```text
python src/main.py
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

Medición reproducible de CPU (desde la carpeta del proyecto):

```powershell
$env:PYTHONPATH = "src"
python tools/benchmark.py
```

Medición reproducible de CPU (desde la carpeta del proyecto):

```powershell
$env:PYTHONPATH = "src"
python tools/benchmark.py
```

## Límites técnicos

El simulador conserva las condiciones y ajustes numéricos consignados en Tarea 2. El diccionario conserva los valores consignados en Tarea 3.

## Roles

Asignar solo con confirmación del grupo: Líder de integración, Auditor PEP 8, Redactor técnico y Revisor de calidad. Registrar los nombres acordados en el documento final y mantener la evidencia de commits correspondiente.
