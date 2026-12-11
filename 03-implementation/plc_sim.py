"""
Virtual PLC Simulation using Modbus TCP.
This simulates a physical device (Level 1) that holds registers representing
machine states (e.g., motor speed, temperature).
"""

from pymodbus.server import StartTcpServer
from pymodbus.datastore import ModbusSequentialDataBlock
from pymodbus.datastore import ModbusSlaveContext, ModbusServerContext

def run_plc():
    print("Starting Virtual PLC on port 5020...")
    print("This simulates an industrial device on the factory floor.")
    
    # Initialize data store with 100 registers
    # These registers represent physical states (e.g., register 0 = Motor Speed)
    # We intentionally set Motor Speed to 100 (Running)
    store = ModbusSlaveContext(
        di=ModbusSequentialDataBlock(0, [0]*100), # Discrete Inputs
        co=ModbusSequentialDataBlock(0, [0]*100), # Coils
        hr=ModbusSequentialDataBlock(0, [100]*100), # Holding Registers (Motor Speed = 100)
        ir=ModbusSequentialDataBlock(0, [0]*100)  # Input Registers
    )
    
    context = ModbusServerContext(slaves=store, single=True)
    
    # Start the server (equivalent to a PLC listening on the network)
    StartTcpServer(context=context, address=("0.0.0.0", 5020))

if __name__ == "__main__":
    run_plc()