"""Safe local Modbus/TCP PLC simulator for the OT security lab.

The simulator exposes a read/write holding-register image only. Bind to
127.0.0.1 by default; container deployments may bind internally to 0.0.0.0
while publishing the port only on the host loopback interface.
"""
from __future__ import annotations

import os


def initial_registers(count: int = 100, motor_speed: int = 100) -> list[int]:
    if not 1 <= count <= 65536:
        raise ValueError("count must be between 1 and 65536")
    if not 0 <= motor_speed <= 65535:
        raise ValueError("motor_speed must be between 0 and 65535")
    return [motor_speed] * count


def build_server_context():
    """Build the pinned PyModbus 3.x register context."""
    from pymodbus.datastore import (
        ModbusDeviceContext,
        ModbusSequentialDataBlock,
        ModbusServerContext,
    )

    registers = initial_registers()
    # PyModbus 3.x maps protocol address zero from datastore address one.
    device = ModbusDeviceContext(
        di=ModbusSequentialDataBlock(1, [0] * len(registers)),
        co=ModbusSequentialDataBlock(1, [0] * len(registers)),
        hr=ModbusSequentialDataBlock(1, registers),
        ir=ModbusSequentialDataBlock(1, [0] * len(registers)),
    )
    return ModbusServerContext(devices=device)


def server_config() -> tuple[str, int]:
    host = os.getenv("PLC_BIND_HOST", "127.0.0.1")
    port = int(os.getenv("PLC_PORT", "5020"))
    if not 1 <= port <= 65535:
        raise ValueError("PLC_PORT must be between 1 and 65535")
    return host, port


def run_plc() -> None:
    from pymodbus.server import StartTcpServer

    host, port = server_config()
    context = build_server_context()
    print(f"Starting virtual PLC on {host}:{port}")
    print("Use only on an isolated lab network; Modbus/TCP provides no authentication.")
    StartTcpServer(context=context, address=(host, port))


if __name__ == "__main__":
    run_plc()
