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


def run_plc() -> None:
    # Import lazily so register-image tests do not require a Modbus server.
    from pymodbus.datastore import (
        ModbusSequentialDataBlock,
        ModbusSlaveContext,
        ModbusServerContext,
    )
    from pymodbus.server import StartTcpServer

    host = os.getenv("PLC_BIND_HOST", "127.0.0.1")
    port = int(os.getenv("PLC_PORT", "5020"))
    if not 1 <= port <= 65535:
        raise ValueError("PLC_PORT must be between 1 and 65535")

    registers = initial_registers()
    store = ModbusSlaveContext(
        di=ModbusSequentialDataBlock(0, [0] * len(registers)),
        co=ModbusSequentialDataBlock(0, [0] * len(registers)),
        hr=ModbusSequentialDataBlock(0, registers),
        ir=ModbusSequentialDataBlock(0, [0] * len(registers)),
    )
    context = ModbusServerContext(slaves=store, single=True)
    print(f"Starting virtual PLC on {host}:{port}")
    print("Use only on an isolated lab network; Modbus/TCP provides no authentication.")
    StartTcpServer(context=context, address=(host, port))


if __name__ == "__main__":
    run_plc()
