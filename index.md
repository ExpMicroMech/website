---
heading: "Look\u00a0small. Think\u00a0big. Build\u00a0better."
permalink: /
class: home
title: "Microscopy and micromechanics research at UBC and Imperial"
description: "Professor Ben Britton’s microscopy and micromechanics group at UBC: EBSD, 3D FIB-SEM, 4D-STEM and more. PhD, Master’s and postdoc opportunities, and research collaboration."
---

<p class="lead">From engineering alloys to meteorites, we reveal what shapes how materials behave.</p>

<nav class="page-index" aria-label="On this page">
<a href="#latest-news">News</a>
<a href="#what-we-do">What we do</a>
<a class="wide-only" href="#look-inside-a-steel">An example of our work</a>
<a class="wide-only" href="#recent-publications">Recent publications</a>
<a class="wide-only" href="#a-place-to-train-and-grow">Training</a>
<a class="wide-only" href="#where-we-work">Where we work</a>
<a href="#work-with-us">Work with us</a>
</nav>

<p>We are the Experimental Micromechanical Characterization Research Group, led by <a href="{{ '/people/' | relative_url }}">Professor Ben Britton</a> at <a href="https://mtrl.ubc.ca/">UBC Materials Engineering</a>, with links to <a href="https://www.imperial.ac.uk/materials/">Imperial College London</a>.</p>

<figure class="hero">
<a href="{{ '/assets/images/techniques/ni-ebsd-hero.jpg' | relative_url }}"><img src="{{ '/assets/images/home/opt/ni-ebsd-hero-900.webp' | relative_url }}" srcset="{{ '/assets/images/home/opt/ni-ebsd-hero-900.webp' | relative_url }} 900w, {{ '/assets/images/home/opt/ni-ebsd-hero-1600.webp' | relative_url }} 1600w" sizes="(max-width: 900px) 100vw, 900px" width="900" height="646" alt="Colour-coded orientation map of nickel grains and twins, with an IPF-X colour key and a 100 micrometre scale bar" fetchpriority="high"></a>
</figure>

<p class="actions">
<a class="button primary" href="{{ '/people/opportunities/' | relative_url }}">Join the group</a>
<a class="button" href="{{ '/research/' | relative_url }}">Explore our research</a>
<a class="button" href="{{ '/publications/' | relative_url }}">Publications</a>
<a class="button" href="{{ '/collaborations/' | relative_url }}">Collaborate with us</a>
</p>

<ul class="facts">
<li><a href="{{ '/publications/' | relative_url }}"><strong>{{ site.data.publications.journal_papers | default: "130+" }}</strong> <span>Peer reviewed papers published to date.<br>Read our work to find out more.</span></a></li>
<li><a href="https://apsc.ubc.ca/news/2026/six-ubc-applied-science-experts-announced-canada-research-chairs"><strong>Tier 1</strong> <span>Canada Research Chair leading the group. Read the UBC news story</span></a></li>
<li><strong>UBC + Imperial</strong> <span>research links across Canada and the UK</span></li>
</ul>

## Latest news

<div id="top-news" class="top-news">
<p>Recent papers, awards and group activities are on our news page.</p>
</div>

<p><a class="button" href="{{ '/news/' | relative_url }}">All news</a></p>

<script src="{{ '/assets/js/news.js' | relative_url }}?v={{ site.time | date: '%s' }}" defer></script>

## What we do

<p>How does a material’s internal structure control the way it behaves? We pair new microscopy with high-fidelity models to find out, across three themes. New to the jargon? See our <a href="{{ '/glossary/' | relative_url }}">glossary of acronyms</a>.</p>

<div class="places trio">
<div>
<h3>Engineering alloys</h3>
<p>How damage starts in metals, solders and ceramics used in aircraft, vehicles, pipelines and reactors.</p>
</div>
<div>
<h3>Earth and planets</h3>
<p>Geological samples, from critical mineral discovery to how planet Earth flows.</p>
</div>
<div>
<h3>Functional and quantum materials</h3>
<p>Structures that could advance computing and energy technologies.</p>
</div>
</div>

<div class="cards">
<article>
<img src="{{ '/assets/images/home/opt/ebsd-zr-twins-600.webp' | relative_url }}" alt="EBSD map of zirconium with deformation twins" width="600" height="450" loading="lazy" decoding="async">
<h3><a href="{{ '/research/ebsd/' | relative_url }}">Electron backscatter diffraction</a></h3>
<p>Mapping crystals, elastic strain and defects.</p>
</article>
<article>
<img src="{{ '/assets/images/home/opt/3d-ebsd-steel-600.webp' | relative_url }}" alt="Three-dimensional orientation map of a steel" width="600" height="338" loading="lazy" decoding="async">
<h3><a href="{{ '/research/3d-microscopy/' | relative_url }}">3D microscopy</a></h3>
<p>FIB tomography, 3D EBSD and EDS, and robotic sectioning.</p>
</article>
<article>
<img src="{{ '/assets/images/home/opt/4d-stem-404.webp' | relative_url }}" alt="4D-STEM spot diffraction pattern" width="404" height="404" loading="lazy" decoding="async">
<h3><a href="{{ '/research/4d-stem/' | relative_url }}">4D-STEM and advanced detectors</a></h3>
<p>A diffraction pattern at every point, in the SEM and STEM.</p>
</article>
<article>
<img src="{{ '/assets/images/home/opt/ecci-defects-600.webp' | relative_url }}" alt="Electron channelling contrast image of a finely structured material, with a 3 micrometre scale bar" width="600" height="400" loading="lazy" decoding="async">
<h3><a href="{{ '/research/ecci/' | relative_url }}">Electron channelling contrast</a></h3>
<p>Seeing defects in bulk samples with ECCI.</p>
</article>
<article>
<img src="{{ '/assets/images/home/opt/dic-slip-bands-card-420.webp' | relative_url }}" alt="Strain map showing slip bands in nickel" width="420" height="280" loading="lazy" decoding="async">
<h3><a href="{{ '/research/dic/' | relative_url }}">Digital image correlation</a></h3>
<p>Watching where strain gathers as materials deform.</p>
</article>
<article>
<img src="{{ '/assets/images/home/opt/zr-diffraction-pattern-600.webp' | relative_url }}" alt="Simulated zirconium diffraction pattern" width="600" height="600" loading="lazy" decoding="async">
<h3><a href="{{ '/research/modelling/' | relative_url }}">Modelling and software</a></h3>
<p>Simulation and crystal plasticity, plus open tools like <a href="https://github.com/ExpMicroMech/AstroEBSD">AstroEBSD</a>.</p>
</article>
</div>

## Look inside a steel

{% include youtube.html id="DjVIjENf8Q4" title="3D EBSD dataset of a steel" %}

<p class="caption">3D EBSD of a steel, 150×150×100 μm³, collected by Dr Ruth Birch at UBC (advised by Professor Ben Britton and Professor Warren Poole). <a href="{{ '/research/3d-microscopy/' | relative_url }}">See more 3D datasets</a>.</p>

## Recent publications

<ul>
{% for paper in site.data.publications.latest %}
<li><a href="{{ paper.url }}">{{ paper.title | escape }}</a>{% if paper.venue != "" %} (<em>{{ paper.venue | escape }}</em>){% endif %}</li>
{% endfor %}
</ul>

<p><a href="{{ '/publications/' | relative_url }}">All publications</a></p>

## A place to train and grow

<figure class="hero">
<img src="{{ '/assets/images/home/opt/group-bowling-2026-900.webp' | relative_url }}" srcset="{{ '/assets/images/home/opt/group-bowling-2026-900.webp' | relative_url }} 900w, {{ '/assets/images/home/opt/group-bowling-2026-1600.webp' | relative_url }} 1600w" sizes="(max-width: 900px) 100vw, 900px" alt="Nine members of the group standing together at a bowling alley" width="900" height="428" loading="lazy" decoding="async">
<figcaption>Group bowling night, 10 December 2026. From left: Simon, Alejandro, Ruth, Sanjith, Yasmeena, Graeme, Ben, Callum and Haroon. Away: Bita, Matt and Allison.</figcaption>
</figure>

<p>Postdocs, graduate students and undergraduates learn to run advanced instruments, write their own code and share their work.</p>

<ul>
<li><strong>Start early:</strong> undergraduates join through summer awards, thesis projects and volunteering.</li>
<li><strong>Learn together:</strong> open lectures on <a href="{{ '/research/resources/' | relative_url }}#learn-with-us">SEM, FIB, EBSD and EDS</a>.</li>
<li><strong>Respect each other:</strong> everyone signs our <a href="{{ '/people/code-of-conduct/' | relative_url }}">code of conduct</a>.</li>
<li><strong>Go far:</strong> our <a href="{{ '/people/alumni/' | relative_url }}">alumni</a> work in universities, national labs, energy, instrument companies and start-ups.</li>
</ul>

<div class="photo-pair">
<figure>
<img src="{{ '/assets/images/home/opt/group-ubc-2024-600.webp' | relative_url }}" srcset="{{ '/assets/images/home/opt/group-ubc-2024-600.webp' | relative_url }} 600w, {{ '/assets/images/home/opt/group-ubc-2024-900.webp' | relative_url }} 900w" sizes="(max-width: 700px) 100vw, 450px" alt="The UBC group seated around a long restaurant table in Vancouver" width="600" height="476" loading="lazy" decoding="async">
<figcaption>At UBC, 2024</figcaption>
</figure>
<figure>
<img src="{{ '/assets/images/home/opt/group-imperial-600.webp' | relative_url }}" srcset="{{ '/assets/images/home/opt/group-imperial-600.webp' | relative_url }} 600w, {{ '/assets/images/home/opt/group-imperial-900.webp' | relative_url }} 900w" sizes="(max-width: 700px) 100vw, 450px" alt="The Imperial group seated around a long restaurant table in London" width="600" height="476" loading="lazy" decoding="async">
<figcaption>With the Imperial team, 20 June 2019</figcaption>
</figure>
</div>

## Where we work

<div class="places">
<div>
<h3>UBC, Vancouver (primary base)</h3>
<p>Plasma FIB-SEM, 4D-STEM in the SEM and a “robot” SEM in development, with our TESCAN TENSOR 100 kV STEM being installed.</p>
<p class="links"><a href="https://mtrl.ubc.ca/research/research-groups/microstructure/">Microstructure Grouping</a> <a href="https://emlab.mtrl.ubc.ca/">Electron Microscopy Laboratory</a> <a href="https://characterization.ubc.ca/">Characterization@UBC</a></p>
</div>
<div>
<h3>Imperial College London</h3>
<p>Our link to the Engineering Alloys theme continues, with Dr Britton as a Visiting Reader.</p>
<p class="links"><a href="https://www.imperial.ac.uk/materials/">Department of Materials</a> <a href="https://www.imperial.ac.uk/engineering-alloys/">Engineering Alloys</a></p>
</div>
</div>

## Work with us

<div class="places trio">
<div>
<h3>Students and visitors</h3>
<p>Postgraduate and postdoc openings, typically one or two UBC honours thesis students a year, and short visits, usually via collaborators.</p>
<p class="links"><a href="{{ '/people/opportunities/' | relative_url }}">Opportunities</a></p>
</div>
<div>
<h3>Industry and training</h3>
<p>Projects on failure and performance, one-to-one microscopy training and custom courses.</p>
<p class="links"><a href="{{ '/collaborations/' | relative_url }}">Collaborate</a> <a href="{{ '/teaching/' | relative_url }}#electron-microscopy-training">Training</a></p>
</div>
<div>
<h3>Researchers and the public</h3>
<p>Borrow our data and code, or find out what we have been talking about.</p>
<p class="links"><a href="{{ '/data/' | relative_url }}">Data</a> <a href="{{ '/software/' | relative_url }}">Software</a> <a href="{{ '/gallery/' | relative_url }}">Gallery</a> <a href="{{ '/resources/' | relative_url }}">Useful links</a> <a href="{{ '/media/' | relative_url }}">Media</a></p>
</div>
</div>
