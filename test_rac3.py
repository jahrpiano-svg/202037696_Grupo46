"""Pruebas funcionales de los módulos integrados."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from rac3.battery_monitor import monitor_battery
from rac3.phocos_registers import (
    MPPT_REGISTERS,
    query_register,
    render_register,
)


class BatteryMonitorTests(unittest.TestCase):
    def test_default_run_matches_twenty_cycle_source_logic(self) -> None:
        result = monitor_battery()
        self.assertEqual(result.cycles, 20)
        self.assertAlmostEqual(result.final_voltage, 26.3)
        self.assertFalse(result.stopped_by_overvoltage)

    def test_overvoltage_stops_before_regular_cycle(self) -> None:
        result = monitor_battery(initial_voltage=31.0)
        self.assertEqual(result.cycles, 1)
        self.assertTrue(result.stopped_by_overvoltage)

    def test_negative_cycle_limit_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            monitor_battery(max_cycles=-1)


class PhocosRegisterTests(unittest.TestCase):
    def test_queries_by_address_and_hardware_name(self) -> None:
        self.assertEqual(query_register(" 0x10 ")[0], "0x10")
        self.assertEqual(query_register("battery")[0], "0x11")

    def test_invalid_or_empty_query_is_safe(self) -> None:
        self.assertIsNone(query_register(""))
        self.assertIsNone(query_register("unknown"))
        self.assertIn("no existe", render_register("unknown"))

    def test_register_data_is_not_mutated_by_query(self) -> None:
        before = {key: value.copy() for key, value in MPPT_REGISTERS.items()}
        query_register("PV_ARRAY")
        self.assertEqual(MPPT_REGISTERS, before)


if __name__ == "__main__":
    unittest.main()
