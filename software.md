---
permalink: /software/
title: "Open-source microscopy and EBSD software"
heading: "Software"
description: "Software from the group for EBSD, ECCI and grain reconstruction, including AstroEBSD, AstroECP, ParentBOR, MTEX workshop scripts and TrueEBSD."
related: ["/data/", "/publications/", "/research/modelling/"]
---

<nav class="page-index" aria-label="On this page">
<a href="#ours">Our code</a>
<a href="#related">Related projects</a>
<a href="#in-use">In use</a>
<a href="#use">Using and citing</a>
</nav>

<p class="lead">We write code to get more out of our microscopes, and we share what we can. Try it, tell us what breaks, and let us know what you would like it to do.</p>

## Our code
{: #ours}

### AstroEBSD
{: .no_toc}

A MATLAB toolbox for EBSD pattern analysis, including pattern indexing, refined template matching and combined EBSD and EDS analysis. Licence: Apache 2.0.

- [Code on GitHub](https://github.com/ExpMicroMech/AstroEBSD) and [wiki](https://github.com/ExpMicroMech/AstroEBSD/wiki)
- [Archived release for direct electron detector data](https://doi.org/10.5281/zenodo.10204583)
- Britton et al. (2018), [AstroEBSD: pattern indexing with methods from astronomy](https://doi.org/10.1107/S1600576718010373)
- [Example data]({{ '/data/' | relative_url }}#try)

### AstroECP
{: .no_toc}

A module within AstroEBSD for electron channelling pattern-informed [electron channelling contrast imaging]({{ '/research/ecci/' | relative_url }}).

- [Code on GitHub](https://github.com/ExpMicroMech/AstroEBSD)
- Qaiser et al. (2026), [AstroECP: towards more practical ECCI](https://doi.org/10.1107/S1600576726000567), with [data](https://doi.org/10.5281/zenodo.15778499)

### ParentBOR
{: .no_toc}

Reconstructs the parent beta grain structure in HCP and BCC materials. Developed by Ruth Birch and Ben Britton. Licence: MIT.

- [Code on GitHub](https://github.com/ExpMicroMech/ParentBOR)

### MTEX workshop
{: .no_toc}

Example data, loading scripts and worked examples for getting EBSD data into [MTEX](https://mtex-toolbox.github.io/) and analysing it. A good place to start if you are new to MTEX.

- [Scripts on GitHub](https://github.com/ExpMicroMech/MTEX_Workshop)

## Related projects
{: #related}

- **TrueEBSD:** corrects spatial distortions in EBSD maps. It has been [re-implemented for MTEX 6](https://github.com/vtvivian/mtex-trueEbsd/releases) and is maintained by Vivian Tong.
- **CrossPy:** an open-source Python framework for [image cross-correlation](https://github.com/ApexBurger/crosspy), based on our MATLAB DIC code, with further work by its authors.

Our HR-EBSD code is private because of commercial sensitivity. If it could help your problem, please [talk to us about collaborating]({{ '/collaborations/' | relative_url }}).

## In use elsewhere
{: #in-use}

- **AstroEBSD:** Yushun Liu and colleagues at the University of Manitoba used it to [map a phase in a magnesium alloy](https://doi.org/10.3390/cryst14110932) that their commercial software could not index correctly.
- **TrueEBSD:** now has [its own page in the MTEX documentation](https://mtex-toolbox.github.io/EBSDTrueEbsd_py.html).
- **Rapid EBSD:** our method for much faster EBSD mapping, developed at Imperial College London, is now a [feature of Bruker’s ESPRIT 2 software](https://www.bruker.com/en/products-and-solutions/elemental-analyzers/eds-wds-ebsd-SEM-Micro-XRF/quantax-ebsd/rapid-ebsd.html).

## Using and citing
{: #use}

Check the licence in each repository before reuse, and please cite the related paper. All our public repositories are on the [group GitHub page](https://github.com/ExpMicroMech), and you can find more tools we find useful on our [external resources]({{ '/resources/' | relative_url }}) page.
