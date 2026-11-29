# Partial Lean formalization of polarization coefficient arithmetic

[Supporting.lean](Supporting.lean) verifies polarization coefficient arithmetic. The Lean file checks the coefficient arithmetic used at the derivative step. Specialization, harmonic ideals and grading are treated in the full proof.

With the pinned toolchain available, run from this directory:

    lake build
    lean -DwarningAsError=true Supporting.lean

See the [axiom report](../receipts/lean-axioms.txt) and [fresh-build receipt](../receipts/lean-fresh.txt).
