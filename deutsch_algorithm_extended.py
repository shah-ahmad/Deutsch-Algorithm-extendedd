from qiskit import QuantumCircuit, Aer, execute
from qiskit.visualization import plot_histogram, plot_bloch_multivector
from qiskit.quantum_info import Statevector

%matplotlib inline

circuit = QuantumCircuit(3, 1)

circuit.x(1)
circuit.h(0)
circuit.h(1)
circuit.h(2)
circuit.barrier()

USE_BALANCED = True

if USE_BALANCED:
    circuit.cx(0, 1)
else:
    pass

circuit.barrier()

circuit.h(0)
circuit.measure(0, 0)

backend = Aer.get_backend('qasm_simulator')
result = execute(circuit, backend=backend, shots=1024).result()
counts = result.get_counts()
print("Measurement:", counts)
plot_histogram(counts)

circuit_no_meas = circuit.remove_final_measurements(inplace=False)
state_backend = Aer.get_backend('statevector_simulator')
state = execute(circuit_no_meas, backend=state_backend).result().get_statevector()
print("Statevector:", state)
plot_bloch_multivector(state)

circuit.draw(output='mpl')
