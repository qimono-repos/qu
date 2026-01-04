namespace Quantum.TGateRotation {
    open Microsoft.Quantum.Intrinsic;
    open Microsoft.Quantum.Diagnostics;

    @EntryPoint()
    operation RunTGate() : Unit {
        use q = Qubit();
        H(q);      // Hadamard
        T(q);      // T-gate rotation (45 degrees)
        
        // This helper shows the state on the Bloch Sphere in the console
        DumpMachine(); 
        
        Reset(q);
        Message("T-gate rotation complete!");
    }
}