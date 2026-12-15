import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03-implementation"))

from plc_sim import initial_registers


def test_initial_register_image_has_expected_safe_baseline():
    registers = initial_registers()
    assert len(registers) == 100
    assert set(registers) == {100}


@pytest.mark.parametrize("count", [0, 65537])
def test_rejects_invalid_register_count(count):
    with pytest.raises(ValueError):
        initial_registers(count=count)


@pytest.mark.parametrize("speed", [-1, 65536])
def test_rejects_out_of_range_register_value(speed):
    with pytest.raises(ValueError):
        initial_registers(motor_speed=speed)
