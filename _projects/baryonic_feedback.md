---
layout: page
title: Baryonic feedback from galaxy clusters
description: Using ACT tSZ clusters with DES lensing masses to pin down how baryons reshape cosmic structure.
img: assets/img/projects/act_suppression.png
importance: 2
category: research
---

Cosmic shear surveys gain most of their statistical power on small scales, around 1 Mpc, where gas blown out by supernovae and active galactic nuclei (**baryonic feedback**) suppresses the matter power spectrum. If we don't model that suppression, we bias cosmology; if we throw those scales away, we lose information.

Galaxy clusters are a direct window onto this physics. Using the flexible **Dark Matter + Baryon (DMB) halo model**, we showed that thermal Sunyaev–Zel'dovich (tSZ) observations of clusters with lensing-calibrated masses can constrain the baryonic impact on cosmic shear ([To et al. 2024](https://arxiv.org/abs/2402.00110)). I then built an end-to-end pipeline that applies this to real data: tSZ-selected clusters from the **Atacama Cosmology Telescope (ACT)** with masses calibrated by **Dark Energy Survey (DES)** weak lensing ([Dalal et al. 2026](https://arxiv.org/abs/2507.04476)).

<div class="row">
  <div class="col-sm-6 mt-3 mt-md-0">
    {% include figure.liquid loading="eager" path="assets/img/projects/act_suppression.png" title="Power spectrum suppression vs baryon fraction" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
  <div class="col-sm-6 mt-3 mt-md-0">
    {% include figure.liquid loading="eager" path="assets/img/projects/act_ym.png" title="ACT Y-M relation vs DMB model" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">
  Left: our constraint (blue) on the suppression of the matter power spectrum versus the cluster baryon fraction, compared with hydrodynamical simulations and other probes. Right: the ACT tSZ–mass relation (black) against DMB model predictions. From <a href="https://arxiv.org/abs/2507.04476">Dalal et al. 2026</a>.
</div>

We find a preference for intermediate-to-strong feedback, consistent with several hydrodynamical simulations and competitive with complementary probes. As Baryons Deliverable Lead for the Roman HLIS Cosmology PIT, I'm now carrying this toward Roman's cosmic shear analysis.

<div class="row">
  <div class="col-sm-12 mt-3">
    {% include figure.liquid path="assets/img/projects/dmb_money.png" title="DMB halo model from SZ clusters" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">
  Fitting the DMB halo model to simulated cluster tSZ–mass measurements (top) predicts the baryonic suppression of the matter correlation function (bottom) in the Magneticum and IllustrisTNG simulations. From <a href="https://arxiv.org/abs/2402.00110">To et al. 2024</a>.
</div>

**Papers**

- **N. Dalal**, C.-H. To, C. Hirata, T.-H. Shin, M. Hilton, S. Pandey, J. R. Bond 2026, _Deciphering baryonic feedback from ACT tSZ galaxy clusters_, JCAP 03, 036. [arXiv:2507.04476](https://arxiv.org/abs/2507.04476) · [journal](https://doi.org/10.1088/1475-7516/2026/03/036)
- C.-H. To, S. Pandey, E. Krause, **N. Dalal**, D. Anbajagane, D. H. Weinberg 2024, _Deciphering baryonic feedback with galaxy clusters_, JCAP 07, 037. [arXiv:2402.00110](https://arxiv.org/abs/2402.00110) · [journal](https://doi.org/10.1088/1475-7516/2024/07/037)
