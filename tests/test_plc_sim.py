import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03-implementation"))

from plc_sim import build_server_context, initial_registers, server_config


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


def test_builds_pymodbus_3_device_context():
    context = build_server_context()
    assert context.device_ids() == [0]
    assert len(context.simdevices) == 1


def test_server_defaults_to_loopback_and_expected_port(monkeypatch):
    monkeypatch.delenv("PLC_BIND_HOST", raising=False)
    monkeypatch.delenv("PLC_PORT", raising=False)
    assert server_config() == ("127.0.0.1", 5020)


def test_rejects_invalid_server_port(monkeypatch):
    monkeypatch.setenv("PLC_PORT", "70000")
    with pytest.raises(ValueError, match="PLC_PORT"):
        server_config()
