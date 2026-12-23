---
title: "Experimental Techniques"
permalink: /techniques/
---

Our group use a wide range of experimental techniques, and a few that we have been developing within the team are listed here.

## Developing research techniques
### 4D-STEM and advanced detectors
{: #4d-stem}

![4D-STEM spot diffraction pattern]({{ "/assets/images/techniques/4d-stem.jpg" | relative_url }}){: .float}

Four-dimensional scanning transmission electron microscopy (4D-STEM) records a diffraction pattern at each point as the electron beam scans across a sample. We are developing 4D-STEM in the SEM, using a Timepix detector on our MIRA, and we use the TESCAN TENSOR, a dedicated 100 kV STEM, to explore materials at the atomic scale.

### [High angular resolution electron backscatter diffraction (HR-EBSD)]({{ "/techniques/hr-ebsd/" | relative_url }})

![Nickel EBSD pattern]({{ "/assets/images/techniques/ni-ebsd-pattern.png" | relative_url }}){: .float}

Conventional EBSD compares diffraction patterns with a look up table (LUT), through some clever analysis routines, to extract crystal orientation with very good precision (0.5 degrees). This is routinely used worldwide to extract maps of crystal orientation, grain morphology and texture in a wide range of material systems.

High resolution EBSD builds upon this technique using image correlation to improve the precision significantly, enabling measurement of residual elastic strain i.e. residual stress (1×10<sup>-4</sup> in strain) and high-precision lattice rotation (0.006 degrees). We use maps of residual strain gradients to extract stored (geometrically necessary) dislocation content and explore microstructural heterogeneity in exquisite detail.

We have an in-house set of software codes developed by our team within MATLAB. We actively collaborate with [Professor Angus Wilkinson](http://users.ox.ac.uk/~ajw/) and his team in Oxford, as well as the commercial team behind CrossCourt ([BLGVantage](http://blgvantage.com/)).

Thanks to the hard work of an active research field, this technique is widely used in the nuclear, aerospace, and semiconductor industries to improve product performance and component life.

Slides from the MTEX 2018 workshop [available here](https://www-user.tu-chemnitz.de/~rahi/mtexWorkshop18/presentations/britton.pdf), and MTEX [demo code here](https://www-user.tu-chemnitz.de/~rahi/download/mtexWorkshop2018/). 

Notes from RMS EBSD 2016 workshop are now [available](https://drive.google.com/file/d/0BzcVPW0PZrI9b0d2ZU84cEFkMGM/view?usp=drive_link&resourcekey=0-gOPTo66Nd2Zl586V4qr5UA). 

If you are interested in EBSD & orientations - check out our open access [EBSD tutorial paper](http://dx.doi.org/10.1016/j.matchar.2016.04.008) & associated [MATLAB + Python codes](https://drive.google.com/open?id=0BzcVPW0PZrI9UzFBNnVSSHlkMGc)
### High spatial resolution digital image correlation (HR-DIC)

![Strain map showing slip bands in nickel]({{ "/assets/images/techniques/dic-slip-bands.jpg" | relative_url }}){: .float}

Digital image correlation involves comparison of a series of video images from deforming samples. These images are compared using sophisticated software algorithms to extract the total (surface) deformation gradient tensor.

We use this technique across a range of length and time scales, using optical and scanning electron microscopy, to generate maps of strain across a range of lengthscales suited to our engineering and science problem.

We have an in-house set of software codes developed by our team within MATLAB. This enables precise understanding of the correlation routine and optimization of our results towards our particular research question.

Image of slip bands in Ni - from Jiang, J., Zhang, T., Dunne, F.P.E., and Britton T.B. Deformation compatibility in a single crystalline Ni superalloy Proceedings of the Royal Society A (2016)

<http://dx.doi.org/10.1098/rspa.2015.0690>
### In situ micromechanical testing

![Indenter above an array of micropillars]({{ "/assets/images/techniques/pillars-indenter.png" | relative_url }}){: .float}

We have been utilizing an Alemnis micro- / nano- indenter housed within a very high performance scanning electron microscope (Zeiss Auriga-40) to enable localized testing of material performance combined with real-time observation of the deformation mechanisms. 

We routinely measure properties such as elastic performance, yield, strain rate sensitivity, and failure of a range of materials. We are developing new insight into strain rate sensitivity and fracture through innovative design of sample geometries and complementary analysis with finite element modelling methods.

We have also been taking our experimental testing rigs to high energy X-ray facilities to perform in situ Laue microdiffraction to probe the internal microstructure of materials during mechanical loading.
## EBSD/AstroEBSD

We have created the AstroEBSD tool kit. This can be found on GitHub (<https://github.com/ExpMicroMech/AstroEBSD>) and some extra EBSD resources from the EBSD 2018 meeting can be found [here]({{ "/techniques/ebsd2019/" | relative_url }}).
## Tutorial Lectures

These lectures form part of the postgraduate EM lecture course at Imperial College London.
<div class="thumbs">
<a href="https://drive.google.com/file/d/14sCAtsT-0BfmoxCG-2O308wDei7ZG11J/view"><img src="{{ "/assets/images/techniques/tutorial-sem.png" | relative_url }}" alt="SEM lecture notes" loading="lazy"><span>SEM notes</span></a>
<a href="https://drive.google.com/file/d/1ihQel5wNKCxk2-R7Q4rO5dYOBLvnjchl/view"><img src="{{ "/assets/images/techniques/tutorial-fib.png" | relative_url }}" alt="FIB lecture notes" loading="lazy"><span>FIB notes</span></a>
<a href="https://drive.google.com/file/d/1_ifgAadOCVADSe_vI1UZ7-gNVkZKw6IB/view"><img src="{{ "/assets/images/techniques/tutorial-ebsd.png" | relative_url }}" alt="EBSD lecture notes" loading="lazy"><span>EBSD notes</span></a>
<a href="https://drive.google.com/file/d/1wIX5bII9aLO-kMNvXIdgpI7j3JzCH_lt/view"><img src="{{ "/assets/images/techniques/tutorial-eds.png" | relative_url }}" alt="EDS lecture notes" loading="lazy"><span>EDS notes</span></a>
</div>

### [EBSD (2021 Notes)](https://drive.google.com/file/d/1_ifgAadOCVADSe_vI1UZ7-gNVkZKw6IB/view?usp=sharing) - [YouTube Video Series (NEW for 2021)](https://www.youtube.com/watch?v=OILBV83d0FQ&list=PLo_ZiAxtCLkqaujdC4pnAF7_rmQ0bPiqT)

* What can EBSD tell you?
* EBSD & Crystal Orientations (ft. basic crystallography)
* Pattern formation and capture
* Pattern indexing
* Validation of Orientation Convention & Coordinate Systems
* EBSD Data Analysis
* Conducting an EBSD experiment
* Some Future Directions

[EBSD lecture for Microscopy Society of Canada / McGill Training School](https://drive.google.com/file/d/1kHRUnydqIcmlHVbgnNA_pp60-AcspJIc/view?usp=sharing)

### [SEM (2020 notes)](https://drive.google.com/file/d/14sCAtsT-0BfmoxCG-2O308wDei7ZG11J/view?usp=sharing) - [YouTube for Recording](https://youtu.be/h3Z2RTAlZSU)

* Resolution limits
* Electron interactions
* Sources
* Depth of field
* Image formation
* Alignment
* Sample preparation

### Focused Ion Beam (FIB) - (2026)

The lectures are broken into 7 sections:

1. Introduction to FIB & Applications
2. Basics of Focused Ion Beams
3. Milling & Polishing
4. Deposition & Etching
5. Lift Outs (TEM, APT, and FIB-SEM Tomography)
6. 3D Tomography + Analysis
7. (Some) Future Directions, & Capabilities @ UBC

The lecture videos can be found [here on YouTube](https://www.youtube.com/playlist?list=PLo_ZiAxtCLkq8aTrEu622S82UmWSDJpEX).

The lecture slides can be found [here as a PDF](https://drive.google.com/file/d/1ihQel5wNKCxk2-R7Q4rO5dYOBLvnjchl/view).

### [EDS/EDX (2020 Notes)](https://drive.google.com/file/d/1wIX5bII9aLO-kMNvXIdgpI7j3JzCH_lt/view?usp=sharing) - [YouTube for Recording](https://youtu.be/vBu9Xzc1TgE)

* EDX fundamentals
* Formation of K, L and M lines
* Peak overlap
* Detector overview - including SDD operation
* SEM vs (S)TEM
* Resolution limits
* Tips & tricks
