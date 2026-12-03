"""Benchmark repetible del simulador; mide CPU del proceso, no hardware."""

import json
import time

from rac3.battery_monitor import monitor_battery


def main() -> None:
    """Ejecuta iteraciones repetidas e informa marcas de CPU observadas."""
    iterations = 50_000
    start_ns = time.process_time_ns()
    for _ in range(iterations):
        monitor_battery()
    end_ns = time.process_time_ns()
    elapsed_ns = end_ns - start_ns
    print(
        json.dumps(
            {
                "iterations": iterations,
                "start_process_time_ns": start_ns,
                "end_process_time_ns": end_ns,
                "elapsed_cpu_ns": elapsed_ns,
                "mean_cpu_ns_per_call": elapsed_ns / iterations,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
