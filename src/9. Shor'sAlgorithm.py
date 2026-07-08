from qiskit import QuantumCircuit

qc = QuantumCircuit(3)

qc.h(0)
qc.cp(1.57,1,0)
qc.cp(0.78,2,0)

print(qc.draw())