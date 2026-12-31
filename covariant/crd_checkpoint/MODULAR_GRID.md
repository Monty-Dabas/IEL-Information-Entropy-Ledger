# RSE modular telemetry — exact offline evidence replay

31 December 2026 · Monty.

Use the unchanged SHA-256-pinned [adaptive certificate](../examples/applications/adaptive_certificate.json)
and the [merged RSE v0.2 proof and implementation](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/9b8709fda15130109ca8cab4163b7e354f0b31a5/applications/recognition_spectral/MODULAR_GRIDS.md).
For each of 127 indexed records take the signed difference
adaptive_reductions - exhaustive_reductions. This is numerical operation
count telemetry, not an evaluation of correctness, balance, or measured
energy. Grids 63,65 are coprime and have interval rank 127; the occupied
forest has 128 bin values, 127 minimum additive channels. Exact inverse
matches all original metric values and conventional batch residue sums.
Direct pointwise storage ties. The frozen signed total is +277; no claimed
improvement in computational reductions follows from this pilot.

Reversing the sequence changes its residue vector despite identical total.
Changing a record identifier while preserving the numeric metric leaves
the residue vector unchanged. Numeric telemetry cannot authenticate
record identity, ordered receipt heads or transaction authorization.
The existing frozen records and ordered checkpoint logic are unchanged.

    PYTHONPATH=/path/to/pinned/RKF/applications python covariant/crd_checkpoint/modular_grid_replay.py --verify

[Certificate](MODULAR_GRID_CERTIFICATE.json).
No change to C-IEL consensus, settlement, wallet, EQL or live ledger.
