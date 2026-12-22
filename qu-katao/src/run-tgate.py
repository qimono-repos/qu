import qsharp

# Initialize the library
qsharp.init(target_profile=qsharp.TargetProfile.Unrestricted)

qsharp_code = """
namespace Quantum.TGateRotation {
    open Microsoft.Quantum.Intrinsic;
    open Microsoft.Quantum.Diagnostics;

    operation TestTGate() : Unit {
        use q = Qubit();
        H(q);
        T(q);
        DumpMachine();
        Reset(q);
    }
}
"""

print("Starting T-Gate Rotation...")

# Use eval to both compile and run in one step for simulators
qsharp.eval(qsharp_code)

# Now call the specific operation
qsharp.eval("Quantum.TGateRotation.TestTGate()")