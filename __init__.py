"""Módulos integrados para la entrega RAC 3."""

from .battery_monitor import monitor_battery
from .phocos_registers import query_register

__all__ = ["monitor_battery", "query_register"]
