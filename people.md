---
title: "People"
heading: "Our Team"
permalink: /people/
class: team
---

<p class="lead">We are a team of materials scientists and engineers who study how microstructure controls the way materials deform and fail. Led by Dr Ben Britton and based at UBC in Vancouver, we develop advanced microscopy and micromechanical methods and apply them to alloys and functional materials.</p>

If you would like to work with us, please see our [current opportunities]({{ "/people/opportunities/" | relative_url }}).

<ul class="jump">
<li><a href="#principal-investigator">Principal Investigator</a></li>
{% for group in site.data.team %}<li><a href="#{{ group.id }}">{{ group.title }} ({{ group.people | size }})</a></li>
{% endfor %}</ul>

## Principal Investigator

<article class="pi">
<h3>Dr Ben Britton</h3>
<p class="role">MEng, DPhil (Oxford), CSci, CEng, FIMMM</p>
<p class="position">Professor and Associate Head (Graduates), UBC Materials Engineering<br>Tier 1 Canada Research Chair<br>Visiting Reader in Metallurgy and Microscopy, Imperial College London</p>
<p>Ben’s research uses advanced characterization to understand the relationship between the structure, properties and performance of engineering alloys used in high-value applications, including nuclear power, aerospace, and oil and gas. He combines techniques such as digital image correlation, electron backscatter diffraction and micromechanical testing to study fatigue crack initiation, plastic deformation and microstructural evolution in metallic and metal–ceramic materials.</p>
<p>Ben is an active member of the UBC Senate and the UBC Faculty Association, and serves as 2nd Vice-President of the Microscopy Society of Canada.</p>
<dl class="pi-links">
<dt>Research</dt>
<dd class="links"><a href="https://scholar.google.com/citations?user=Py3Jx9sAAAAJ">Google Scholar</a> <a href="https://orcid.org/0000-0001-5343-9365">ORCID</a></dd>
<dt>Profiles</dt>
<dd class="links"><a href="https://mtrl.ubc.ca/faculty/ben-britton/">UBC</a> <a href="https://www.imperial.ac.uk/people/b.britton">Imperial College London</a> <a href="https://bsky.app/profile/bmatb.bsky.social">Bluesky</a></dd>
<dt>Email</dt>
<dd>{% include email.html who="ubc" %}</dd>
</dl>
</article>

{% for group in site.data.team %}
<h2 id="{{ group.id }}">{{ group.title }} ({{ group.people | size }})</h2>
<div class="cards team-cards">
{% for p in group.people %}<article>
<h3>{{ p.name }}</h3>
{% if p.background %}<p class="role">{{ p.background }}</p>{% endif %}
<p>{{ p.about }}</p>
{% if p.support %}<p class="support">{{ p.support }}</p>{% endif %}
{% if p.scholar or p.orcid %}<p class="links">{% if p.scholar %}<a href="{{ p.scholar }}" aria-label="{{ p.name }} on Google Scholar">Google Scholar</a> {% endif %}{% if p.orcid %}<a href="https://orcid.org/{{ p.orcid }}" aria-label="{{ p.name }} on ORCID">ORCID</a>{% endif %}</p>{% endif %}
</article>
{% endfor %}</div>
{% endfor %}
## Our Community

- Past members are listed on our [alumni page]({{ "/people/alumni/" | relative_url }}).
- Moments from the group’s history are collected in our [archive of group photos]({{ "/people/photos/" | relative_url }}).
- All group members are expected to follow our [Code of Conduct]({{ "/people/code-of-conduct/" | relative_url }}).

## Honourable Mentions

### Waffles

Waffles (the 🐕) keeps us entertained, and will often be found joining group activities & around UBC.
