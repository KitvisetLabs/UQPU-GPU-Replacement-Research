# Outside drift shared latent interpolation — R148

Research owner: Kanutsanan Pongpanna. เปลี่ยนจากปลายช่วงของตัวอย่างจำลองเป็นตัวแปรแฝงต่อเนื่องร่วมกัน และตรวจจุดกลับทิศของผลคูณอัตรา

R147 two finite coupled endpoint scenarios. R148 interpolates eligibility and conditional error affinely in a shared z∈[0,1] for each coupling label, on a fixed five-point source-share grid. Support is affine in z, pooled error margin quadratic; clip support interval and evaluate endpoints plus interior stationary point exactly. Compare full latent possible/robust against endpoint-only. Endpoint possible implies full possible; full robust implies endpoint robust, not converses in general. These are stipulated toy rates, not source probabilities or causal effects, no protected history, source authority, native device, hardware, or inference. Actual host source CI pending. Next: explicit unknown latent distribution and moment bounds, not measured probability.
