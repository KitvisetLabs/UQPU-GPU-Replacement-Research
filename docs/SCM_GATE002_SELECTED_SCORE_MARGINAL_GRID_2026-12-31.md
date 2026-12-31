# SCM GATE002 R142 — selected score exact on independently declared inclusion grid

Research owner: Kanutsanan Pongpanna. ตัวอย่างคณิตศาสตร์จำลอง: เปลี่ยนสัดส่วนการคัดเข้าแต่ละกลุ่มอย่างอิสระ และจำกัดช่วงคะแนนตามค่าที่เป็นไปได้ ไม่ใช่การตรวจวัดจริง

R141 [marginal tolerance](SCM_GATE002_MARGINAL_TOLERANCE_SCOPE_2026-12-31.md) gave conservative selected outer intervals. R142 sharpens at each predeclared finite grid point: inclusion pairs (1/4,3/4),(1/2,1/2),(3/4,1/4),(3/8,5/8), weight 1/2,5/8,3/4, support τ1/2,5/8, tolerance 0,1/64,1/32. Local signed covariance bands intersect Fréchet; aggregate marginal covariance adds between-profile term; clip to ±ε then selected score r+T/d. For fixed marginals and weight the interval is attainable exactly; no inference between grid points. Separate support and covariance feasibility. Equal inclusion removes between-profile covariance, reversed inclusion may reverse its sign. E0/E1 ordinary synthetic only; no actual sensing, people, surveillance, entities, communication or measured false positives. Abhidhamma ethical/source-critical lens, not physical proof.

Run `python benchmarks/experiments/scm_gate002_selected_score_marginal_grid.py`. Actual CPU source CI pending. Next: exact selected bounds with variable source weights in a continuous fixed pair.
