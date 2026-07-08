from qiskit import QuantumCircuit
import numpy as np

theta = np.pi/3

qc = QuantumCircuit(2)

qc.ry(theta,0)
qc.cx(0,1)


print(qc.draw())
