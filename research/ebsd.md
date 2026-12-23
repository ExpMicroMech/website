---
title: "Electron backscatter diffraction"
permalink: /research/ebsd/
---

![EBSD map of zirconium with deformation twins]({{ "/assets/images/home/ebsd-zr-twins.png" | relative_url }}){: .float}

**What it is.** In the SEM, electrons scattering from a tilted crystal form a pattern of bands that works like a fingerprint of the lattice. Scan the beam and you get a map of grains, orientations and phases.

**What we bring.** We have been working with EBSD for almost twenty years. It is part of our everyday toolkit for quantitative analysis of microstructure and texture, and we take it further: into 3D through serial sectioning, and alongside energy dispersive X-ray spectroscopy (EDS) to connect crystal structure with chemistry.

We also like to build new methods. A particular strength is cross-correlation-based high angular resolution EBSD (HR-EBSD), developed together with Professor Angus Wilkinson and his team. It measures elastic strain and subtle variations in lattice rotation in real materials, with a precision of about 1×10<sup>-4</sup> (in strain, and in radians of rotation), giving access to stresses and geometrically necessary dislocation densities.

More recently, we have been working on new indexing algorithms, pattern matching (both spherical and non-spherical approaches), pattern simulation, direct electron detectors and advanced diffraction-based imaging.

## Read

- Britton et al. (2016), [Tutorial: crystal orientations and EBSD, or which way is up?](https://doi.org/10.1016/j.matchar.2016.04.008)
- Jiang, Britton and Wilkinson (2013), [measuring geometrically necessary dislocation density with HR-EBSD](https://doi.org/10.1016/j.ultramic.2012.11.003)
- Zhang et al. (2025), [comparing Kikuchi diffraction geometries in the SEM](https://doi.org/10.1016/j.matchar.2025.114853), with [data](https://doi.org/10.5281/zenodo.14111773)

Software and data:

- [AstroEBSD](https://github.com/ExpMicroMech/AstroEBSD), our open pattern analysis toolbox
- [MTEX workshop scripts and example data](https://github.com/ExpMicroMech/MTEX_Workshop), for use with [MTEX](https://mtex-toolbox.github.io/)
- [ParentBOR](https://github.com/ExpMicroMech/ParentBOR), for reconstructing parent beta grains
- [Deformed iron EBSD dataset](https://zenodo.org/record/2609221)

Watch: [our EBSD lecture series](https://www.youtube.com/watch?v=OILBV83d0FQ&list=PLo_ZiAxtCLkqaujdC4pnAF7_rmQ0bPiqT)

Our HR-EBSD code is private and not publicly available, due to commercial sensitivity. If HR-EBSD could help with your research, please get in touch.

![Flow diagram of the HR-EBSD method in steps]({{ "/assets/images/techniques/hr-ebsd-method.png" | relative_url }}){: .narrow}

## Background reading

- [How HR-EBSD works: method, history and references]({{ '/research/ebsd/hr-ebsd/' | relative_url }})
- [EBSD 2019 workshop resources]({{ '/research/ebsd/ebsd2019/' | relative_url }})

[All research themes]({{ '/research/' | relative_url }})
