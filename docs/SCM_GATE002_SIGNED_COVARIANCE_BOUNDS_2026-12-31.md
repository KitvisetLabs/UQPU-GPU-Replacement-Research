# SCM GATE002 R137 — signed covariance intervals

Research owner: Kanutsanan Pongpanna. ทดสอบขอบเขตความสัมพันธ์ที่มีเครื่องหมายบวกหรือลบในกลุ่มจำลอง ไม่ใช่หลักฐานการตรวจวัดผีหรือสื่อสารจริง

R136 [profile covariance](SCM_GATE002_PROFILE_COVARIANCE_BAND_2026-12-31.md) allowed symmetric bands. R137 stipulates signed intervals [0,1/16],[-1/16,0] and cross-profile combinations. Intersect r*s + interval with Fréchet limits; separately test strict A positive [1/8,1/4] versus impossible A negative [-1/4,-1/8]. The latter fails joint feasibility, unlike τ3/4 which fails support. Positive and negative cases compare with independence for fixed denominators and unknown source proportions. No empirical covariance, measured false positives, actual sensing, surveillance, persons, entities or communication, E0/E1 only. Abhidhamma is the ethical/source-critical lens, not a physical proof.

Run `python benchmarks/experiments/scm_gate002_signed_covariance_bounds.py`. Actual CPU CI [52940482572](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52940482572) passed. [Raw packet](../benchmarks/results/scm-gate002-signed-covariance-bounds-2026-12-31.json). Next: independently constrained covariance total versus profile-specific signs.
