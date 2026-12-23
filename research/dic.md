---
permalink: /research/dic/
title: "Digital image correlation (DIC) in the SEM"
heading: "Digital image correlation"
summary: "Digital image correlation tracks a surface pattern before and after deformation to map displacement and strain. We use it at high resolution in the SEM to see slip bands and strain near grain boundaries, alongside HR-EBSD and crystal plasticity modelling."
description: "High-resolution digital image correlation (HR-DIC) in the SEM: mapping slip bands and strain localization, with papers, data and open software."
related: ["/research/ebsd/", "/research/modelling/", "/research/ecci/"]
image: "/assets/images/techniques/dic-slip-bands.jpg"
article: true
section: "Research"
---

{::options toc_levels="2" /}

* TOC
{:toc}

## What is digital image correlation?

![Strain map showing slip bands in nickel]({{ "/assets/images/techniques/dic-slip-bands.jpg" | relative_url }}){: .float}

Put a fine speckle pattern on a surface, take images before and after deforming it, and track how the speckles move. The result is a map of surface displacements which can be used to calculate and understand the surface 2D strain tensor with high spatial resolution.

## What we bring

At high resolution in the SEM, we can see strain gathering into individual slip bands and near boundaries. Pair that with [HR-EBSD]({{ '/research/ebsd/hr-ebsd/' | relative_url }}) and [crystal plasticity modelling]({{ '/research/modelling/' | relative_url }}) and you can test ideas about why cracks start where they do. We use our own analysis code, and an in situ stage is being set up on our MIRA SEM.

## Read

- Jiang et al. (2016), [deformation compatibility in a single crystal nickel superalloy](https://doi.org/10.1098/rspa.2015.0690)
- Guan et al. (2017), [crystal plasticity modelling and HR-DIC of slip in nickel alloys](https://doi.org/10.1016/j.ijplas.2016.10.001)
- Zhang et al. (2016), [crack nucleation using modelling, HR-DIC and HR-EBSD](https://doi.org/10.1098/rspa.2015.0792), with [data](https://doi.org/10.5281/zenodo.33847)

## Software

Our MATLAB DIC code was the basis for [CrossPy](https://github.com/ApexBurger/crosspy), an open-source Python framework for image cross-correlation, whose authors added further work including Heaviside-based handling of discontinuities. Larger samples can also use 3D DIC in [other UBC facilities](https://cmpe.ubc.ca/facilities/).

Image: slip bands in nickel, from Jiang et al. (2016).
{: .caption}
