# SCM GATE002 R138 — separately stipulated aggregate conditional covariance

Research owner: Kanutsanan Pongpanna. ตัวอย่างคณิตศาสตร์จำลอง: เงื่อนไขความแปรปรวนร่วมรวมที่เป็นอิสระจากข้อสมมติรายกลุ่ม ไม่ใช่การตรวจวัดจริง

R137 [signed intervals](SCM_GATE002_SIGNED_COVARIANCE_BOUNDS_2026-12-31.md) permitted A positive and B negative. R138 adds independently stipulated weighted within-profile covariance C=(1−w)cA+w cB, not the total mixture covariance (which also includes between-profile effects). Fréchet plus profile signs bound each; C is separately clipped. For unknown w, intersections with constant C endpoints partition the range into affine pieces; positive denominator implies ratio extrema at breakpoints. C=0 can preserve selected-score arithmetic despite permitted profile dependence. C∈[1/32,1/16] restricts feasible source weight to at most 1/2, infeasible at τ5/8. C∈[1/8,1/4] has no joint solution. E0/E1 synthetic only; no actual covariance, sensing, people, surveillance, entities, communication or measured false positive rates. Abhidhamma is the ethical/source-critical lens, not a physical proof.

Run `python benchmarks/experiments/scm_gate002_aggregate_covariance_constraint.py`. Actual CPU source CI pending. Next: distinguish within-profile versus total mixture covariance explicitly.
