# Artículo de sustentación técnica: integración de módulos de monitoreo

**Curso:** Lenguajes Interpretados (202037696)  
**Grupo:** 46 (según los documentos individuales)  
**Autor del material fuente:** Jorge Alexander Hernández Rojas  
**Otros integrantes:** [COMPLETAR con nombres confirmados]  
**Repositorio:** [PEGAR URL real de `202037696_Grupo46`]

## Resumen

Se integraron dos desarrollos educativos previos en una aplicación modular de Python: una simulación de reglas de operación para un banco de baterías de 24 V y una consulta por dirección o etiqueta de un diccionario de registros atribuido al controlador Phocos CIS-MPPT. La reconstrucción conserva los umbrales, acciones y datos que aparecen en Tarea 2 y Tarea 3, y organiza las funciones con nombres descriptivos, validación básica, documentación y pruebas. La solución representa lógica de software; no constituye una medición ni una validación del hardware físico.

## Metodología ABR e integración

El trabajo se organizó como Aprendizaje Basado en Retos (ABR): se partió de la necesidad de reunir ejercicios independientes en una solución común; se identificaron sus entradas, reglas y salidas en los PDF; se reconstruyeron los módulos con responsabilidades separadas; y se comprobó su comportamiento con casos automatizados. La integración usa `battery_monitor.py` para la lógica de baterías, `phocos_registers.py` para consulta e interpretación de banderas y `main.py` como punto de entrada. Se aplicaron convenciones PEP 8 con sangría consistente, nombres en `snake_case`, constantes en mayúsculas, docstrings y líneas de longitud moderada. Las pruebas se ejecutan con `unittest`.

## Resultados y marcas de tiempo CPU

La simulación implementa hasta 20 ciclos y las condiciones originales: alarma por encima de 30 V, regla de descarga por debajo de 21 V, flotación entre 21 y 27.5 V y acción térmica en el intervalo restante. En la ejecución de referencia con 24 V termina en 26.3 V tras 20 ciclos. La consulta busca las direcciones 0x10, 0x11 y 0x15 o las etiquetas PV_ARRAY, BATTERY y LOAD_RELAY.

**Medición local reproducible:** se ejecutaron 50.000 llamadas a `monitor_battery()`. Las marcas `process_time_ns` fueron 109.375.000 ns al inicio y 390.625.000 ns al final: 281.250.000 ns de CPU total y 5.625 ns promedio por llamada. Es una medición de la simulación en el entorno de desarrollo; no representa latencia de hardware ni una comparación entre versiones. El resultado puede variar entre equipos.

Las pruebas verifican la corrida base, el corte por sobretensión, la entrada vacía o desconocida y la búsqueda por dirección y etiqueta. **Resultado final de pruebas:** 6 pruebas aprobadas, 0 fallidas (`unittest`).

## Impacto potencial y límites

La separación entre adquisición lógica, reglas y consulta facilita que un equipo de mantenimiento revise límites y estados antes de integrar una interfaz con un sistema de supervisión. Como posibilidad futura, una versión validada podría apoyar la detección temprana de condiciones anómalas y documentar la trazabilidad de parámetros. Esto es un impacto potencial razonado, no una descripción de un despliegue industrial realizado. Antes de cualquier uso real se requieren datasheet exacto, verificación de unidades y tolerancias, pruebas con hardware, análisis de fallos, calibración y revisión de seguridad. Los datos de Tarea 3 se preservaron como referencia de origen y no se certifican.

## Reflexión DUA

El Diseño Universal para el Aprendizaje invita a presentar el contenido y las interacciones de más de una manera. En este prototipo, las salidas de texto identifican el valor y su interpretación, mientras que las funciones y pruebas separan la lógica para que pueda revisarse por partes. Para mejorar el acceso, la siguiente iteración debería añadir instrucciones claras en lenguaje sencillo, una opción de salida accesible, ejemplos de entrada y una guía visual del flujo, de modo que distintas personas puedan comprender y comprobar el sistema con apoyos adecuados.

## Evidencias colaborativas pendientes

**Contributors:** [INSERTAR captura real de GitHub Insights > Contributors].  
**Auditoría cruzada (máximo 5 renglones):** [PEGAR réplica técnica real del foro; indicar grupo y URL revisados].  
**Roles confirmados:** [COMPLETAR nombres de las cuatro personas/roles; no atribuir funciones sin acuerdo del grupo].

## Referencias

Python Software Foundation. (2026). *Built-in types: Comparisons*. Python 3.14 documentation. https://docs.python.org/3/library/stdtypes.html  
Python Software Foundation. (2026). *Errors and exceptions*. Python 3.14 documentation. https://docs.python.org/3/tutorial/errors.html  
Python Software Foundation. (2026). *unittest - Unit testing framework*. Python 3.14 documentation. https://docs.python.org/3/library/unittest.html
