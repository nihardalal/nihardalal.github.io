---
layout: page
title: The Roman point spread function
description: Physics-first simulations of Roman's PSF, and getting ready for commissioning.
img: assets/img/projects/psfsim_psfs.png
importance: 1
category: research
---

Weak lensing measures tiny, coherent distortions in galaxy shapes, so the telescope's own blurring pattern, the **point spread function (PSF)**, has to be understood to exquisite precision. Roman's PSF changes with wavelength, position on the focal plane, and the state of the optics, and it picks up subtle detector effects.

I lead development of **[PSFSim](/projects/psfsim/)**, which ray-traces Roman's optical system to build the PSF from first principles and then layers on detector effects. Because it is physics-forward, we can perturb the optics (misalignments, aberrations, ghosts) and ask what the data would look like, which is exactly what we need to prepare for commissioning.

<div class="row">
  <div class="col-sm mt-3 mt-md-0">
    {% include figure.liquid loading="eager" path="assets/img/projects/psfsim_psfs.png" title="Simulated Roman PSFs" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">
  Simulated polychromatic PSFs in all eight Roman imaging filters (log scale), from PSFSim. The diffraction spikes and hexagonal structure come from the secondary-mirror struts and pupil mask. From <a href="https://arxiv.org/abs/2609.28821">Dalal et al. 2026</a>.
</div>

<div class="row">
  <div class="col-sm-12 mt-3">
    {% include figure.liquid path="assets/img/projects/psfsim_ghost.png" title="Optical ghost" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">
  An optical ghost from a stray reflection: its wavefront (left) and resulting image on the detector (right). Ghosts like this are one of the commissioning applications studied with PSFSim.
</div>

As Commissioning Co-Deliverable Lead for the HLIS Cosmology PIT, I'm also working on using **diffraction spikes as a focus-calibration tool** and on the **sub-pixel response** of Roman's detectors, together with the undergraduate researchers I mentor.

<div class="row">
  <div class="col-sm-12 mt-3">
    {% include figure.liquid path="assets/img/projects/filter_refraction.png" title="Filter-substrate refraction" class="img-fluid rounded z-depth-1" zoomable=true %}
  </div>
</div>
<div class="caption">
  How light refracts through Roman's filter substrate, shifting the image sideways and along the optical axis in a wavelength-dependent way. From <a href="https://arxiv.org/abs/2606.11305">Berlfein et al. 2026</a>.
</div>

**Papers**

- N. Dalal et al. 2026, _PSFSim: PhySics First Simulations for the Point Spread Function of the Roman Space Telescope_, submitted to PASJ. [arXiv:2609.28821](https://arxiv.org/abs/2609.28821) · [code](https://github.com/Roman-HLIS-Cosmology-PIT/PSFSim)
- F. Berlfein, R. Mandelbaum, T. Zhang, **N. Dalal**, et al. 2026, _Modeling the impact of filter-substrate refraction in the Roman point spread function_. [arXiv:2606.11305](https://arxiv.org/abs/2606.11305)
