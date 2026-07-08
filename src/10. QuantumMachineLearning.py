from qiskit import QuantumCircuit
import numpy as np

x = np.pi/4

qc = QuantumCircuit(1)

qc.ry(x,0)

print(qc.draw())