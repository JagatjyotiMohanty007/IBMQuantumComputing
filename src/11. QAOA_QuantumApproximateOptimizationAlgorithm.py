from qiskit import QuantumCircuit
import numpy as np

gamma = np.pi/3
beta = np.pi/4

qc = QuantumCircuit(2)

qc.h([0,1])

qc.cx(0,1)
qc.rz(2*gamma,1)
qc.cx(0,1)

qc.rx(2*beta,0)
qc.rx(2*beta,1)

print(qc.draw())