from qiskit import QuantumCircuit

qc = QuantumCircuit(2)

qc.cz(0,1)

print(qc.draw())