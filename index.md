---
heading: "Seeing how materials perform"
permalink: /
class: home
title: "Microscopy and micromechanics research at UBC and Imperial"
description: "The Experimental Micromechanical Characterization Research Group, led by Professor Ben Britton at UBC with links to Imperial College London, uses EBSD, 3D FIB-SEM, 4D-STEM and more to understand how materials deform and fail."
---

<nav class="page-index" aria-label="On this page">
<a href="#latest-news">News</a>
<a href="#what-we-do">What we do</a>
<a href="#look-inside-a-steel">An example of our work</a>
<a href="#recent-publications">Recent publications</a>
<a href="#a-place-to-train-and-grow">Training</a>
<a href="#where-we-work">Where we work</a>
<a href="#work-with-us">Work with us</a>
</nav>

<p class="lead">We are the Experimental Micromechanical Characterization Research Group. We develop new ways to see, measure and understand how the microstructure of engineering materials controls their strength, damage and failure.</p>

<p>Led by <a href="{{ '/people/' | relative_url }}">Professor Ben Britton</a>, we are based primarily in <a href="https://mtrl.ubc.ca/">Materials Engineering at the University of British Columbia</a>, Vancouver, and we maintain a presence at <a href="https://www.imperial.ac.uk/materials/">Imperial College London</a>.</p>

<figure class="hero">
<a href="{{ '/assets/images/techniques/ni-ebsd-hero.jpg' | relative_url }}"><img src="{{ '/assets/images/techniques/ni-ebsd-hero-900.jpg' | relative_url }}" srcset="{{ '/assets/images/techniques/ni-ebsd-hero-900.jpg' | relative_url }} 900w, {{ '/assets/images/techniques/ni-ebsd-hero.jpg' | relative_url }} 1800w" sizes="(max-width: 900px) 100vw, 900px" width="900" height="646" alt="Colour-coded orientation map of nickel grains and twins, with an IPF-X colour key and a 100 micrometre scale bar"></a>
<figcaption>Electron backscatter diffraction map, revealing the grain structure and crystal orientations of a polycrystalline nickel sample. Micrograph by Ben Britton (Department of Materials Engineering, UBC Vancouver) on the APREO.</figcaption>
</figure>

<p class="actions">
<a class="button primary" href="{{ '/people/opportunities/' | relative_url }}">Join the group</a>
<a class="button" href="{{ '/research/' | relative_url }}">Explore our research</a>
<a class="button" href="{{ '/publications/' | relative_url }}">Publications</a>
<a class="button" href="{{ '/collaborations/' | relative_url }}">Collaborate with us</a>
</p>

<ul class="facts">
<li><a href="{{ '/publications/' | relative_url }}"><strong>{{ site.data.publications.journal_papers | default: "130+" }}</strong> <span>papers published to date. Read our work to find out more</span></a></li>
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

<p>One question links our work: how does the internal structure of a material control the way it behaves? We develop new characterization techniques, combine experiments with high-fidelity models, and apply them across three connected themes.</p>

<ul>
<li><strong>Engineering alloys in demanding service:</strong> aircraft engines, vehicles, pipelines and nuclear reactors rely on materials that survive harsh conditions. We find out how deformation and damage start in aluminum, titanium and zirconium alloys, steels, nickel superalloys, solders and ceramics, so that they can be better designed, manufactured and looked after.</li>
<li><strong>Earth and planetary materials:</strong> we bring the same tools to geological samples, supporting critical mineral discovery and helping to understand the rheology of planet Earth.</li>
<li><strong>Functional and quantum materials:</strong> we explore the structure of materials, including quantum materials, that could advance computing and energy technologies.</li>
</ul>

<div class="cards">
<article>
<img src="{{ '/assets/images/home/ebsd-zr-twins.png' | relative_url }}" alt="EBSD map of zirconium with deformation twins" loading="lazy">
<h3><a href="{{ '/research/ebsd/' | relative_url }}">Electron backscatter diffraction</a></h3>
<p>Advanced analysis, including high angular resolution EBSD, of microstructures, elastic strain and defects.</p>
</article>
<article>
<img src="{{ '/assets/images/home/3d-ebsd-steel.jpg' | relative_url }}" alt="Three-dimensional orientation map of a steel" loading="lazy">
<h3><a href="{{ '/research/3d-microscopy/' | relative_url }}">3D microscopy</a></h3>
<p>Analytical FIB analysis, including 3D EBSD and EDS, and robot-enhanced slice and view.</p>
</article>
<article>
<img src="{{ '/assets/images/techniques/4d-stem.jpg' | relative_url }}" alt="4D-STEM spot diffraction pattern" loading="lazy">
<h3><a href="{{ '/research/4d-stem/' | relative_url }}">4D-STEM and advanced detectors</a></h3>
<p>Developing 4D-STEM-in-SEM, and unlocking new materials discovery at the atomic scale with 100 kV STEM.</p>
</article>
<article>
<img src="{{ '/assets/images/home/ecci-defects.jpg' | relative_url }}" alt="Electron channelling contrast image of a finely structured material, with a 3 micrometre scale bar" loading="lazy">
<h3><a href="{{ '/research/ecci/' | relative_url }}">Electron channelling contrast</a></h3>
<p>Electron channelling contrast imaging (ECCI) to look at defects in materials.</p>
</article>
<article>
<img src="{{ '/assets/images/techniques/dic-slip-bands-card.jpg' | relative_url }}" alt="Strain map showing slip bands in nickel" loading="lazy">
<h3><a href="{{ '/research/dic/' | relative_url }}">Digital image correlation</a></h3>
<p>Measuring how strain localizes across length scales, using our own analysis codes.</p>
</article>
<article>
<img src="{{ '/assets/images/gallery/zr-diffraction-pattern.jpg' | relative_url }}" alt="Simulated zirconium diffraction pattern" loading="lazy">
<h3><a href="{{ '/research/modelling/' | relative_url }}">Modelling and software</a></h3>
<p>Pattern simulation, image analysis, crystal plasticity and dislocation dynamics, including the open <a href="https://github.com/ExpMicroMech/AstroEBSD">AstroEBSD</a> toolkit.</p>
</article>
</div>

## Look inside a steel

{% include youtube.html id="DjVIjENf8Q4" title="3D EBSD dataset of a steel" %}

<p class="caption">3D EBSD of a steel, 150×150×100 μm³, collected by Dr Ruth Birch at UBC (advised by Dr Ben Britton and Dr Warren Poole). <a href="{{ '/research/3d-microscopy/' | relative_url }}">See more 3D datasets</a>.</p>

## Recent publications

<ul>
{% for paper in site.data.publications.latest %}
<li><a href="{{ paper.url }}">{{ paper.title | escape }}</a>{% if paper.venue != "" %} ({{ paper.venue | escape }}){% endif %}</li>
{% endfor %}
</ul>

<p><a href="{{ '/publications/' | relative_url }}">All publications</a></p>

## A place to train and grow

<figure class="hero">
<img src="{{ '/assets/images/home/group-bowling-2026.jpg' | relative_url }}" alt="Nine members of the group standing together at a bowling alley" width="2000" height="952">
<figcaption>Group bowling night, 10 December 2026. From left: Simon, Alejandro, Ruth, Sanjith, Yasmeena, Graeme, Ben, Callum and Haroon. Away: Bita, Matt and Allison.</figcaption>
</figure>

<p>Our community brings together postdoctoral researchers, PhD and Master’s students and undergraduates, often co-supervised with colleagues in other research groups. Members learn to run advanced instruments, write their own analysis code and communicate their work.</p>

<ul>
<li><strong>Research from the start:</strong> undergraduates join through summer awards, thesis projects and volunteering.</li>
<li><strong>Shared training:</strong> lecture materials on <a href="{{ '/research/resources/' | relative_url }}#learn-with-us">SEM, FIB, EBSD and EDS</a>.</li>
<li><strong>A respectful culture:</strong> everyone signs up to our <a href="{{ '/people/code-of-conduct/' | relative_url }}">code of conduct</a>, covering inclusion, mental health, working hours and authorship.</li>
<li><strong>Where people go:</strong> <a href="{{ '/people/' | relative_url }}">alumni</a> have moved into universities, national laboratories, the energy sector, instrument companies and start-ups.</li>
</ul>

<div class="photo-pair">
<figure>
<img src="{{ '/assets/images/home/group-ubc-2024.jpg' | relative_url }}" alt="Group meal in Vancouver" loading="lazy">
<figcaption>At UBC, 2024</figcaption>
</figure>
<figure>
<img src="{{ '/assets/images/home/group-imperial.jpg' | relative_url }}" alt="Group meal in London" loading="lazy">
<figcaption>With the Imperial team, 20 June 2019</figcaption>
</figure>
</div>

## Where we work

<div class="places">
<div>
<h3>UBC, Vancouver (primary base)</h3>
<p>Part of the <a href="https://mtrl.ubc.ca/research/research-groups/microstructure/">Microstructure Grouping</a> in Materials Engineering. Our current work uses plasma FIB-SEM, 4D-STEM in the SEM and an automated "robot" SEM that we are developing, and our TESCAN TENSOR 100 kV STEM is being installed.</p>
<p class="links"><a href="https://mtrl.ubc.ca/">UBC Materials Engineering</a> <a href="https://emlab.mtrl.ubc.ca/">Electron Microscopy Laboratory</a> <a href="https://characterization.ubc.ca/">Characterization@UBC</a></p>
</div>
<div>
<h3>Imperial College London</h3>
<p>We remain linked to the <a href="https://www.imperial.ac.uk/engineering-alloys/">Engineering Alloys</a> theme in the Department of Materials, where Dr Britton is a Visiting Reader. See our <a href="{{ '/research/resources/' | relative_url }}">equipment</a> and <a href="{{ '/collaborations/' | relative_url }}">collaborations</a>.</p>
<p class="links"><a href="https://www.imperial.ac.uk/materials/">Imperial Department of Materials</a> <a href="https://www.imperial.ac.uk/engineering-alloys/">Engineering Alloys</a></p>
</div>
</div>

## Work with us

<ul>
<li><strong>Students and postdocs:</strong> see <a href="{{ '/people/opportunities/' | relative_url }}">current opportunities and how to get in touch</a>.</li>
<li><strong>Undergraduates:</strong> we typically have one or two undergraduate students each year through the honours thesis program at UBC.</li>
<li><strong>Visitors:</strong> we accept visiting students, typically via our collaborators, to study and work with us at UBC for a short duration.</li>
<li><strong>Training:</strong> we offer <a href="{{ '/teaching/' | relative_url }}#electron-microscopy-training">one-to-one microscopy training and custom courses for companies</a>.</li>
<li><strong>Industry:</strong> we help partners understand failure and performance through <a href="{{ '/collaborations/' | relative_url }}">commercial and longer-term projects</a>.</li>
<li><strong>Researchers and the public:</strong> explore our <a href="{{ '/collaborations/' | relative_url }}">collaborations</a>, <a href="{{ '/resources/' | relative_url }}">resources</a> and <a href="{{ '/media/' | relative_url }}">public engagement</a>.</li>
</ul>
