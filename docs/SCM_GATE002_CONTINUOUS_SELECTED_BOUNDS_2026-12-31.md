# SCM GATE002 R143 — continuous selected score bounds for fixed inclusion pairs

Research owner: Kanutsanan Pongpanna. กลับจากตารางจำลองไปสู่ช่วงต่อเนื่องที่พิสูจน์ได้ โดยแยกค่าขอบเขตแน่นอนและค่าที่อยู่ในช่วงรับรอง

R142 [finite grid](SCM_GATE002_SELECTED_SCORE_MARGINAL_GRID_2026-12-31.md) clipped exact local covariance at fixed w. R143 uses two fixed pairs (1/4,3/4),(1/2,1/2), continuous w∈[1/4,3/4], support τ, tolerance ε. Both unclipped selected endpoints are affine ratios with strictly positive derivative (asserted cross-product); clipped r±ε/d is increasing because r'=b−a>ε(sB−sA)/τ². Therefore max/min of increasing branches increase, and extrema are at feasible weight endpoints. For unequal pair, marginal lower covariance decreases on admitted w≥1/2, upper positive. Exact zero boundary remains893/1288; nonzero irrational first feasible root is bracketed rationally, its selected lower extremum bounded via r+ε/d; upper exact. Equal inclusion has no between term, all admitted weights feasible. E0/E1 ordinary synthetic only; no actual physical sensing, surveillance, entities or communication. Abhidhamma as ethical/source-critical lens, not proof.

Run `python benchmarks/experiments/scm_gate002_continuous_selected_bounds.py`. Actual CPU source CI pending. Next: continuous reverse-inclusion case with derivative sign changes handled explicitly.
