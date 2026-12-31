# SCM GATE002 R139 — marginal versus within-profile covariance scope

Research owner: Kanutsanan Pongpanna. แยกความแปรปรวนร่วมภายในกลุ่มออกจากความแปรปรวนร่วมรวมของตัวอย่างจำลอง ไม่ใช่การตรวจวัดจริง

R138 [within-profile aggregate](SCM_GATE002_AGGREGATE_COVARIANCE_CONSTRAINT_2026-12-31.md) stipulates C=(1−w)cA+w cB. Here total marginal covariance T=C+w(1−w)(rB−rA)(sB−sA). Evaluate separate fixed synthetic source weights 1/2,5/8,3/4, not a continuous range. Within C=0 leaves between-profile dependency; T=0 implies selected conditional score equals marginal score provided inclusion mass positive, but may be impossible given local signs. At w1/2 and5/8 T=0 infeasible; w3/4 feasible. Clip separate within/marginal constraints before taking selected score. E0/E1 only; no actual covariance, people, sensing, surveillance, entity, communication or measured false positive rates. Abhidhamma is the ethical/source-critical lens, not a physical proof.

Run `python benchmarks/experiments/scm_gate002_marginal_covariance_scope.py`. Actual CPU CI [52943035331](https://github.com/KitvisetLabs/UQPU-GPU-Replacement-Research/actions/runs/52943035331) passed. [Raw packet](../benchmarks/results/scm-gate002-marginal-covariance-scope-2026-12-31.json). Next: total-covariance sign uncertainty over continuous mixture range.
