# RAC 3 - Integración de Tareas 2 y 3

Proyecto del curso **Lenguajes Interpretados (202037696)**. Integra la simulación lógica del banco de baterías de 24 V y el diccionario de consulta de registros Phocos CIS-MPPT, a partir de los PDF Tarea 2 y Tarea 3.

## Integrantes y trazabilidad

- Integrante con fuente individual disponible: Jorge Alexander Hernández Rojas.
- Integrantes adicionales: **[COMPLETAR con nombres confirmados por el grupo]**.
- Repositorio: **[PEGAR URL real del repositorio público `202037696_Grupo46`]**.
- Contributors de GitHub: **[INSERTAR captura real de Insights > Contributors]**.
- Auditoría intergrupal: **[COMPLETAR con grupo, repositorio y réplica real de máximo 5 renglones]**.

No se han creado commits en GitHub ni se ha realizado auditoría intergrupal desde este paquete. La captura de Contributors debe mostrar actividad real de las personas integrantes; asignar roles en el informe no sustituye esa evidencia.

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

El simulador conserva las condiciones y ajustes numéricos consignados en Tarea 2. El diccionario conserva los valores consignados en Tarea 3. No se verificó su exactitud frente a un datasheet del fabricante ni se conectó a hardware. Este proyecto es educativo y no debe usarse para controlar equipos reales.

## Roles

Asignar solo con confirmación del grupo: Líder de integración, Auditor PEP 8, Redactor técnico y Revisor de calidad. Registrar los nombres acordados en el documento final y mantener la evidencia de commits correspondiente.
