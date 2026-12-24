---
permalink: /research/ebsd/
title: "Electron backscatter diffraction (EBSD)"
heading: "Electron backscatter diffraction"
summary: "EBSD maps the crystal orientation and phases of a material in the scanning electron microscope. Our group, at UBC with links to Imperial College London, uses it in 2D and 3D and develops new analysis methods, including high angular resolution EBSD (HR-EBSD) for elastic strain and dislocation density."
description: "EBSD and HR-EBSD research at UBC: crystal orientation, phase, elastic strain and dislocation mapping in the SEM, with open tools, tutorials and key papers."
related: ["/research/3d-microscopy/", "/research/ecci/", "/research/4d-stem/", "/teaching/"]
image: "/assets/images/home/ebsd-zr-twins.png"
article: true
section: "Research"
---

{::options toc_levels="2" /}

* TOC
{:toc}

## What is EBSD?

![EBSD map of zirconium with deformation twins]({{ "/assets/images/home/opt/ebsd-zr-twins-full.webp" | relative_url }}){: .float}

In the SEM, electrons scattering from a tilted crystal form a pattern of bands that works like a fingerprint of the lattice. Scan the beam and you get a map of grains, orientations and phases.

## What we bring

We have been working with EBSD for almost twenty years. It is part of our everyday toolkit for quantitative analysis of microstructure and texture, and we take it further: into 3D through [serial sectioning]({{ '/research/3d-microscopy/' | relative_url }}), and alongside energy dispersive X-ray spectroscopy (EDS) to connect crystal structure with chemistry.

We also like to build new methods. A particular strength is cross-correlation-based [high angular resolution EBSD (HR-EBSD)]({{ '/research/ebsd/hr-ebsd/' | relative_url }}), developed together with Professor Angus Wilkinson and his team. It measures elastic strain and subtle variations in lattice rotation in real materials, with a precision of about 1×10<sup>-4</sup> (in strain, and in radians of rotation), giving access to stresses and geometrically necessary dislocation densities.

More recently, we have been working on new indexing algorithms, pattern matching (both spherical and non-spherical approaches), pattern simulation, [direct electron detectors]({{ '/research/4d-stem/' | relative_url }}) and advanced diffraction-based imaging.

## Read

- Britton et al. (2016), [Tutorial: crystal orientations and EBSD, or which way is up?](https://doi.org/10.1016/j.matchar.2016.04.008)
- Jiang, Britton and Wilkinson (2013), [measuring geometrically necessary dislocation density with HR-EBSD](https://doi.org/10.1016/j.ultramic.2012.11.003)
- Zhang et al. (2025), [comparing Kikuchi diffraction geometries in the SEM](https://doi.org/10.1016/j.matchar.2025.114853), with [data](https://doi.org/10.5281/zenodo.14111773)

## Software and data
{: #software-and-data}

See our [software]({{ '/software/' | relative_url }}) and [data]({{ '/data/' | relative_url }}) pages for the full picture.

- [AstroEBSD](https://github.com/ExpMicroMech/AstroEBSD), our open pattern analysis toolbox
- [MTEX workshop scripts and example data](https://github.com/ExpMicroMech/MTEX_Workshop), for use with [MTEX](https://mtex-toolbox.github.io/)
- [ParentBOR](https://github.com/ExpMicroMech/ParentBOR), for reconstructing parent beta grains
- [Deformed iron EBSD dataset](https://zenodo.org/record/2609221)

## Watch

[Our EBSD lecture series](https://www.youtube.com/watch?v=OILBV83d0FQ&list=PLo_ZiAxtCLkqaujdC4pnAF7_rmQ0bPiqT)

Our HR-EBSD code is private and not publicly available, due to commercial sensitivity. If HR-EBSD could help with your research, please get in touch.

![Flow diagram of the HR-EBSD method in steps]({{ "/assets/images/home/opt/hr-ebsd-method-full.webp" | relative_url }}){: .narrow}

## Background reading

- [How HR-EBSD works: method, history and references]({{ '/research/ebsd/hr-ebsd/' | relative_url }})
- [EBSD 2019 workshop resources]({{ '/research/ebsd/ebsd2019/' | relative_url }})
