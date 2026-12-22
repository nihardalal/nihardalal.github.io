---
layout: page
title: PSFSim
description: Lead developer. Physics-first ray-tracing simulator of the Roman Space Telescope PSF.
img: assets/img/projects/psfsim_raytrace.png
importance: 1
category: software
github: Roman-HLIS-Cosmology-PIT/PSFSim
---

**PSFSim** simulates the point spread function of Roman's Wide Field Instrument from the optics up. It ray-traces the telescope and instrument, includes a field-dependent pupil mask and Zernike path differences, and adds detector effects. Because every piece is physical, you can perturb the optics or detectors and see how the PSF responds.

[GitHub](https://github.com/Roman-HLIS-Cosmology-PIT/PSFSim) · [Documentation](https://psfsim.readthedocs.io/en/latest/index.html) · [Example notebooks](https://psfsim.readthedocs.io/en/latest/notebooks.html) · [Paper (arXiv:2609.28821)](https://arxiv.org/abs/2609.28821)

<div class="row">
  <div class="col-sm-12 mt-3 mt-md-0">
    {% include figure.liquid loading="eager" path="assets/img/projects/psfsim_raytrace.png" title="PSFSim ray trace" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">
  Rays traced through Roman's optical train (primary and secondary mirrors, fold mirrors, tertiary) onto the 18 detectors of the Wide Field Instrument.
</div>

<div class="row">
  <div class="col-sm-12 mt-3">
    {% include figure.liquid path="assets/img/projects/psfsim_psfs.png" title="PSFSim PSFs in every filter" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">
  Output: polychromatic PSFs in all eight imaging filters.
</div>

### Getting started

```bash
git clone https://github.com/Roman-HLIS-Cosmology-PIT/PSFSim.git
cd PSFSim
pip install -e .
```

Then work through the [example notebooks](https://psfsim.readthedocs.io/en/latest/notebooks.html) in the documentation.

Written with Chris Hirata, Charuhas Shiveshwarkar, Elle Moore, Katherine Laliotis, Anthony Harbo Torres, Chun-Hao To, and David Kuhtenia.
