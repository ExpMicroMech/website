---
title: "Home"
heading: "Seeing how materials perform"
permalink: /
class: home
---

<p class="lead">We are the Experimental Micromechanical Characterisation Research Group. We develop new ways to see, measure and understand how the microstructure of engineering materials controls their strength, damage and failure.</p>

<p>Led by <a href="{{ '/people/' | relative_url }}">Professor Ben Britton</a>, we are based primarily in <a href="https://mtrl.ubc.ca/">Materials Engineering at the University of British Columbia</a>, Vancouver, and we maintain a presence at <a href="http://www.imperial.ac.uk/engineering/departments/materials/">Imperial College London</a>.</p>

<figure class="hero">
<img src="{{ '/assets/images/home/group-bowling-2026.jpg' | relative_url }}" alt="Nine members of the group standing together at a bowling alley" width="2000" height="952">
<figcaption>Group bowling night, 10 December 2026. From left: Simon, Alejandro, Ruth, Sanjith, Yasmeena, Graeme, Ben, Callum and Haroon. Not pictured: Bita, Matt and Allison.</figcaption>
</figure>

<p class="actions">
<a class="button primary" href="{{ '/people/opportunities/' | relative_url }}">Join the group</a>
<a class="button" href="{{ '/research/' | relative_url }}">Explore our research</a>
<a class="button" href="{{ '/publications/' | relative_url }}">Read our research</a>
</p>

<ul class="facts">
<li><a href="{{ '/publications/' | relative_url }}"><strong>{{ site.data.publications.journal_papers | default: "130+" }}</strong> <span>papers published to date. Read our work to find out more</span></a></li>
<li><strong>Tier 1</strong> <span>Canada Research Chair leading the group</span></li>
<li><strong>UBC + Imperial</strong> <span>research links across Canada and the UK</span></li>
</ul>

## What we do

<p>Materials in aircraft engines, vehicles, pipelines and nuclear reactors have to survive demanding conditions. We combine experiments with high-fidelity models to find out how deformation and damage start, so that alloys can be better designed, manufactured and looked after. Our work spans aluminium, titanium and zirconium alloys, steels, nickel superalloys, solders, ceramics and functional materials.</p>

<p>We also explore materials from the geological and earth sciences, supporting critical mineral discovery and helping to understand the rheology of planet Earth.</p>

<p>We develop new techniques and apply them to materials such as functional materials for advancing computing and energy applications, including quantum materials.</p>

<div class="cards">
<article>
<img src="{{ '/assets/images/home/ebsd-zr-twins.png' | relative_url }}" alt="EBSD map of zirconium with deformation twins" loading="lazy">
<h3><a href="{{ '/techniques/hr-ebsd/' | relative_url }}">Electron backscatter diffraction</a></h3>
<p>Advanced analysis, including high angular resolution EBSD, of microstructures, elastic strain and defects.</p>
</article>
<article>
<img src="{{ '/assets/images/home/3d-ebsd-steel.jpg' | relative_url }}" alt="Three-dimensional orientation map of a steel" loading="lazy">
<h3><a href="{{ '/techniques/3d-data/' | relative_url }}">3D microscopy</a></h3>
<p>Analytical FIB analysis, including 3D EBSD and EDS, and robot-enhanced slice and view.</p>
</article>
<article>
<img src="{{ '/assets/images/techniques/ni-ebsd-pattern.png' | relative_url }}" alt="Electron diffraction pattern from nickel" loading="lazy">
<h3><a href="{{ '/people/' | relative_url }}">4D-STEM and advanced detectors</a></h3>
<p>Developing 4D-STEM-in-SEM, and unlocking new materials discovery at the atomic scale with 100 kV STEM.</p>
</article>
<article>
<img src="{{ '/assets/images/home/ecci-defects.jpg' | relative_url }}" alt="Electron channeling contrast image of a finely structured material, with a 3 micrometre scale bar" loading="lazy">
<h3><a href="{{ '/publications/' | relative_url }}">Electron channeling contrast</a></h3>
<p>Electron channeling contrast imaging (ECCI) to look at defects in materials.</p>
</article>
<article>
<img src="{{ '/assets/images/techniques/dic-slip-bands.jpg' | relative_url }}" alt="Strain map showing slip bands in nickel" loading="lazy">
<h3><a href="{{ '/techniques/' | relative_url }}">Digital image correlation</a></h3>
<p>Measuring how strain localises across length scales, using our own analysis codes.</p>
</article>
<article>
<img src="{{ '/assets/images/gallery/zr-diffraction-pattern.jpg' | relative_url }}" alt="Simulated zirconium diffraction pattern" loading="lazy">
<h3><a href="{{ '/software-tools/' | relative_url }}">Modelling and software</a></h3>
<p>Pattern simulation, image analysis, crystal plasticity and dislocation dynamics, including the open <a href="https://github.com/benjaminbritton/AstroEBSD">AstroEBSD</a> toolkit.</p>
</article>
</div>

## Look inside a steel

{% include youtube.html id="DjVIjENf8Q4" title="3D EBSD dataset of a steel" %}

<p class="caption">3D EBSD of a steel, 150×150×100 μm³, collected by Dr Ruth Birch at UBC (advised by Dr Ben Britton and Dr Warren Poole). <a href="{{ '/techniques/3d-data/' | relative_url }}">See more 3D datasets</a>.</p>

## Recent research

<ul>
{% for paper in site.data.publications.latest %}
<li><a href="{{ paper.url }}">{{ paper.title | escape }}</a>{% if paper.venue != "" %} ({{ paper.venue | escape }}){% endif %}</li>
{% endfor %}
</ul>

<p><a href="{{ '/publications/' | relative_url }}">All publications</a></p>

## A place to train and grow

<p>Our community brings together postdoctoral researchers, PhD and Masters students and undergraduates, often co-supervised with colleagues in other research groups. Members learn to run advanced instruments, write their own analysis code and communicate their work.</p>

<ul>
<li><strong>Research from the start:</strong> undergraduates join through summer awards, thesis projects and volunteering.</li>
<li><strong>Shared training:</strong> lecture materials on <a href="{{ '/techniques/' | relative_url }}">SEM, FIB, EBSD and EDS</a>.</li>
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
<p>Part of the <a href="https://mtrl.ubc.ca/research/research-groups/microstructure/">Microstructure Grouping</a> in Materials Engineering. Our current work uses plasma FIB-SEM, the TESCAN TENSOR 4D-STEM and an automated "robot" SEM that we are developing.</p>
</div>
<div>
<h3>Imperial College London</h3>
<p>We remain linked to the <a href="http://www3.imperial.ac.uk/engineeringalloys">Engineering Alloys</a> theme in the Department of Materials, where Dr Britton is a Visiting Reader. See our <a href="{{ '/equipment/' | relative_url }}">equipment</a> and <a href="{{ '/collaborations/' | relative_url }}">collaborations</a>.</p>
</div>
</div>

## Work with us

<ul>
<li><strong>Students and postdocs:</strong> see <a href="{{ '/people/opportunities/' | relative_url }}">current opportunities and how to get in touch</a>.</li>
<li><strong>Undergraduates:</strong> we typically have one or two undergraduate students each year through the honours thesis program at UBC.</li>
<li><strong>Visitors:</strong> we accept visiting students, typically via our collaborators, to study and work with us at UBC for a short duration.</li>
<li><strong>Industry:</strong> we help partners understand failure and performance through <a href="{{ '/consulting/' | relative_url }}">consulting and longer-term projects</a>.</li>
<li><strong>Researchers and the public:</strong> explore our <a href="{{ '/collaborations/' | relative_url }}">collaborations</a>, <a href="{{ '/resources/' | relative_url }}">resources</a> and <a href="{{ '/media/' | relative_url }}">public engagement</a>.</li>
</ul>

## Latest news

<p>Follow us on <a href="https://bsky.app/profile/expmicromech.com">Bluesky</a>, find @bmatb on <a rel="me" href="https://mastodon.social/@bmatb">Mastodon</a>, read the <a href="{{ '/blog/' | relative_url }}">blog</a> or browse the <a href="{{ '/news-archive/' | relative_url }}">news archive</a>.</p>

<script src="https://cdn.jsdelivr.net/npm/bsky-embed@0.0.5/dist/bsky-embed.es.js" async></script>
<div class="feed"><bsky-embed username="expmicromech.com" limit="3"></bsky-embed></div>
<script>
// Stop long post text from widening the Bluesky widget beyond the page.
customElements.whenDefined('bsky-embed').then(function () {
  var root = document.querySelector('bsky-embed').shadowRoot;
  if (!root) return;
  var style = document.createElement('style');
  style.textContent = ':host{display:block} div,p,a{min-width:0;max-width:100%} p,a,span{overflow-wrap:anywhere} img{max-width:100%}';
  root.appendChild(style);
});
</script>
