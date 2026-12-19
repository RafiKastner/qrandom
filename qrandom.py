import string
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime import QiskitRuntimeService
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler
from qiskit.transpiler import generate_preset_pass_manager

def qrand_int(max: int) -> int:
    nbits = max.bit_length()
    service = QiskitRuntimeService()
    backend = service.least_busy(simulator=False, operational=True)

    qc = QuantumCircuit(nbits)
    qc.h(range(nbits))
    qc.measure_all()

    pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
    isa_circuit = pm.run(qc)

    sampler = Sampler(mode=backend)

    while True:
        job = sampler.run([isa_circuit], shots=1)

        result = job.result()
        bitstring = result[0].data.meas.get_bitstrings()[0]
        value = int(bitstring, 2)

        if value < max:
            return value

if __name__ == "__main__":
    print(qrand_int(100))
