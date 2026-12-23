---
title: "High angular resolution EBSD (HR-EBSD)"
permalink: /research/ebsd/hr-ebsd/
section: "Research"
parent: "/research/ebsd/"
article: true
description: "How high angular resolution EBSD (HR-EBSD) measures elastic strain, lattice rotation and dislocation density using cross-correlation: method, history, limits and references."
summary: "HR-EBSD compares diffraction patterns by cross-correlation to measure small changes in elastic strain and lattice rotation, from which stress and geometrically necessary dislocation density can be estimated. This page explains the method, its history and its limits."
related: ["/research/ebsd/", "/research/dic/", "/research/modelling/"]
---

High angular resolution electron backscatter diffraction (HR-EBSD) measures lattice rotation and residual elastic strain (and hence stress, through Hooke’s law) with very high precision. Conventional, Hough-based EBSD measures lattice rotation to within about 0.5°. HR-EBSD tracks small changes in the diffraction pattern, which brings this to about 0.006° and lets us measure deviatoric elastic strain with a precision of about 1×10<sup>-4</sup>.

{::options toc_levels="2" /}

* TOC
{:toc}

## How it works

An EBSD pattern is a direct projection of the crystal lattice, and each Kikuchi band comes from diffraction by a particular set of lattice planes. If we distort the lattice, the bands move on the screen and the angles between them change. We can find those changes by measuring how features in the pattern shift, but we need to measure the shifts very precisely to get at the elastic strain.

![Flow diagram of the HR-EBSD method in steps]({{ "/assets/images/techniques/hr-ebsd-method.png" | relative_url }}){: .narrow}

The HR-EBSD method, step by step, from the review by Britton et al. [1]. The step numbers below refer to this figure.
{: .caption}

### Capturing patterns (step 1)

We set up the scanning electron microscope as for a normal EBSD experiment. We capture patterns at high resolution (with minimal binning) and with low noise (using longer exposure times), and save them for offline image analysis.

### Choosing a reference and regions of interest (step 2)

We start with Hough-based EBSD data to explore the grain structure of the sample. We then pick one reference point in each grain and compare every other pattern in that grain with it. Ideally, the reference is a point of known strain, so that we can describe the strain state of the grain in absolute terms. Often this is not possible, and we report how strain varies within each grain.

Next, we extract regions of interest (ROIs) from the reference pattern. For a one-megapixel pattern, these are typically 256×256 pixels. We convert the intensities in each ROI into the Fourier domain and filter them, then do the same for each test pattern.

### Cross-correlation (step 3)

Cross-correlation is a numerical way of finding the best fit between two sets of data. For efficiency, we do it in the Fourier domain. The cross-correlation function tells us how well the reference and test ROIs match as we shift one slightly with respect to the other, and its peak marks the best translation between them. We upsample around the peak to estimate the shift to a fraction of a pixel: because we know the local gradients of the function, we can estimate where the peak really lies.

Repeating this for every ROI gives us a set of pattern shifts, which form the basis of the strain measurement.

### Finding strain and rotation (step 4)

We then find the distortion of the unit cell that best fits the geometry of the observed shifts. A key ingredient is an accurate knowledge of the pattern centre (the point on the detector closest to where diffraction happens on the sample) and the distance to it. Standard tensor methods then separate the distortion into elastic strain and lattice rotation.

A change in the volume of the unit cell does not change the angles between bands, so HR-EBSD cannot see hydrostatic strain directly. To recover the full 3D strain tensor, we assume that the surface is traction free (the out-of-plane normal stress is zero) and use Hooke’s law together with the crystal orientation.

### Handling large rotations (steps 5 and 6)

Large lattice rotations distort the patterns significantly, so the modern form of the technique, which is needed for strain analysis in metals, adds a remapping step. A first pass of cross-correlation estimates the rotation. We then remap the test pattern to bring it closer to the reference, and cross-correlate again to measure the strain precisely.

For a fuller discussion of the method, see the review by Britton et al. [1].

## A short history

Angus Wilkinson, Graham Meaden and David Dingley developed HR-EBSD, setting out the technique in the “WMD” papers of 2006 [2, 3]. Many people have contributed improvements since then, although the core method remains largely the same. Some highlights from the literature are:

- error analysis using simulated patterns, by Villert et al. [4]
- robust fitting to solve for the strain tensor, by Britton and Wilkinson [5]
- remapping algorithms, introduced by Maurice et al. [6] and Britton and Wilkinson [7]
- analysis of geometrically necessary dislocations (GNDs) around indents in iron (BCC) [8], around carbides in nickel superalloys (FCC) [9] and around indents in titanium (HCP) [10]
- a study of the reference pattern problem, which showed how difficult it is to use a simulated diffraction pattern as the reference [11]
- tracing to NIST standards using atomic force microscopy (AFM) and Raman analysis, by Vaudin et al. [12, 13]
- studies of precision, accuracy and detectors, by Britton et al. [14, 15]
- analysis of pattern overlap and its effect on accuracy, by Tong et al. [16]

## Where things stand today

*Commentary, December 2026.* Work to improve HR-EBSD continues, and we still use the technique from time to time, although funding limits mean it is not a current research project for us.

The literature suggests that HR-EBSD is now used more widely, but major challenges remain. Extremely subtle effects related to channelling-in and channelling-out phenomena, together with the limits of detector precision, make it very challenging to determine absolute strain. To date, very few general approaches completely address the concerns raised by Britton et al. [11].

## Learn more

- [EBSD tutorial paper](https://doi.org/10.1016/j.matchar.2016.04.008) on crystal orientations (open access), with MATLAB and Python code (the original download is no longer online)
- MTEX 2018 workshop: [slides](https://www-user.tu-chemnitz.de/~rahi/mtexWorkshop18/presentations/britton.pdf) and [demonstration code](https://www-user.tu-chemnitz.de/~rahi/download/mtexWorkshop2018/)
- RMS EBSD 2016 workshop: [notes](https://drive.google.com/file/d/0BzcVPW0PZrI9b0d2ZU84cEFkMGM/view?usp=drive_link&resourcekey=0-gOPTo66Nd2Zl586V4qr5UA)

## References

1. Britton, Jiang, Karamched and Wilkinson (2013), JOM
2. Wilkinson, Meaden and Dingley (2006), Ultramicroscopy
3. Wilkinson, Meaden and Dingley (2006), Materials Science and Technology
4. Villert, Maurice, Wyon and Fortunier (2009), Journal of Microscopy
5. Britton and Wilkinson (2011), Ultramicroscopy
6. Maurice, Driver and Fortunier (2012), Ultramicroscopy
7. Britton and Wilkinson (2012), Ultramicroscopy
8. Wilkinson and Randman (2010), Philosophical Magazine
9. Karamched and Wilkinson (2011), Acta Materialia
10. Britton, Liang, Dunne and Wilkinson (2010), Proceedings of the Royal Society A
11. Britton, Maurice, Fortunier, Driver, Day, Meaden, Dingley, Mingard and Wilkinson (2010), Ultramicroscopy
12. Vaudin, Gerbig, Stranick and Cook (2008), Applied Physics Letters
13. Vaudin, Stan, Gerbig and Cook (2011), Ultramicroscopy
14. Britton, Jiang, Clough, Tarleton, Kirkland and Wilkinson (2013), Ultramicroscopy 135, 126–135
15. Britton, Jiang, Clough, Tarleton, Kirkland and Wilkinson (2013), Ultramicroscopy 135, 136–141
16. Tong, Jiang, Wilkinson and Britton (2015), Ultramicroscopy

