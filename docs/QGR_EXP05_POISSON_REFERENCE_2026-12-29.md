# EXP-05 — frozen Dirichlet Poisson scalar reference (2026-12-29)

**Status:** classical exact reference and binary64 solver diagnostic passed, no timed baseline or quantum resource estimate. Independent of unresolved EXP-00 target/SDK/QAOA controls, no quantum comparison allowed. [Starting main](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/commit/d6cbee9277c686ea9e89e466ba66737d0a1305fb).

## Actual result and method
The [Batch 146 frozen contract](BATCH_146_QGR_EXP001_EXECUTION_CONTRACTS.md#3-exp-05-first-structured-matrix-candidate) specifies tridiag(-1,2,-1), b=e1, scalar z=e1^T A^-1 e1 = N/(N+1), N in {16,32,64,128,256,512,1024}. Without changing study points, implement Thomas elimination separately in rational arithmetic and binary64; independently verify solution entries (N-i)/(N+1), i=0..N-1, by the recurrence and zero boundary, and verify residual. Accepted output is only x[0], not an entire vector.

Seven sizes passed exact scalar, exact zero residual, independent full diagnostic vector, and binary64 absolute diagnostic tolerance 1e-12. Five deliberately non-frozen sizes and a deliberately wrong vector were rejected/detected. Largest observed scalar error 6.67e-16, residual infinity norm 2.23e-16, forward infinity norm 1.70e-13, no timing. Analytic eigenvalues 2-2cos(kπ/(N+1)) follow from sine eigenvectors satisfying Dirichlet boundaries; computed stable half-angle endpoint values yield condition-2 about 116.46 at N=16 and 425,802 at N=1024. This is a conditioning observation, not QSVT degree or speedup; index register 4..10 bits is not total logical qubits.

[Exact executable](../benchmarks/experiments/qgr_exp05_poisson_reference.py), [actual per-size results](../benchmarks/results/qgr-exp05-poisson-reference-2026-12-29.json), [A–H all-pair and FND/EQN record](../integration/INT-20261229-EXP05-POISSON-REFERENCE.json). Exact proposed runner executed in memory on CPython 3.12.16. Reproduce:
```sh
python benchmarks/experiments/qgr_exp05_poisson_reference.py
```

## Sources and rights
- Owner Kanutsanan Pongpanna and KitvisetLabs contributors: [Batch146 frozen matrix/sweep and acceptance](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/blob/d6cbee9277c686ea9e89e466ba66737d0a1305fb/docs/BATCH_146_QGR_EXP001_EXECUTION_CONTRACTS.md), 2026-11-27, project original authorized materials Apache-2.0 ([LICENSE](../LICENSE)).
- Python Software Foundation and CPython contributors, Python 3.12.16: [Fraction rational arithmetic](https://docs.python.org/3.12/library/fractions.html), [math](https://docs.python.org/3.12/library/math.html), [JSON](https://docs.python.org/3.12/library/json.html), [PSF license](https://docs.python.org/3.12/license.html), accessed 2026-12-29. Uses installed stdlib; no third-party code copied. Thomas recurrence and spectrum here are elementary derivations from the frozen matrix, not a reproduction of external source code.
  
## Limitations and next
- Qiskit not installed on this host; EXP-00 real SDK decoding/QAOA energy remains open; relevant pending branches #148/#149/#150/#156 not merged or substituted. No QPU job or simulator submitted.
- No matched physical timed CPU/GPU baseline, full accepted-task or resident timing, or precision target for comparative benchmarking. Null quantum fields explicitly prevent an implied zero cost or unsupported hardware count.
- Next: finish EXP-00 adapter controls with pinned SDK and actual decoder, then EXP-01 tuned matched measurement; for EXP-05 freeze comparison tolerance/access model and derive block encoding alpha and certified polynomial/approximation cost before any ideal circuit or QPU-resource claim. Device mapping/QEC, energy, manufacturing, finance, FND/EQN and all scientific frontiers remain subject to independent evidence, with all A–H reviewed in the integration record. No physical-compression or strategic affordability result.
