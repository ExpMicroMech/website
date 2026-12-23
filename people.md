---
title: "People"
heading: "Our Team"
permalink: /people/
class: team
description: "Meet Professor Ben Britton and the students and postdocs in our materials characterization group at UBC and Imperial College London."
related: ["/people/opportunities/", "/people/alumni/", "/research/"]
---

<p class="lead">Our people are what make this group. We are curious, skilled materials scientists and engineers, led by Dr Ben Britton and based at UBC in Vancouver, who build new ways to see how materials deform and fail, and who help one another do excellent work.</p>

## Meet the team

<ul class="jump">
<li><a href="#principal-investigator">Principal Investigator</a></li>
<li><a href="#principal-in-fetch-igator">Principal In-fetch-igator</a></li>
{% for group in site.data.team %}<li><a href="#{{ group.id }}">{{ group.title }} ({{ group.people | size }})</a></li>
{% endfor %}</ul>

## Principal Investigator

<article class="pi">
{% include mugshot.html name="Dr Ben Britton" placeholder="man" %}
<h3>Dr Ben Britton</h3>
<p class="role">MEng, DPhil (Oxford), CSci, CEng, FIMMM</p>
<p class="position">Professor and Associate Head (Graduates), UBC Materials Engineering<br><a href="https://apsc.ubc.ca/news/2026/six-ubc-applied-science-experts-announced-canada-research-chairs">Tier 1 Canada Research Chair</a><br>Visiting Reader in Metallurgy and Microscopy, Imperial College London</p>
<p>Ben’s research uses advanced characterization to understand the relationship between the structure, properties and performance of engineering alloys used in high-value applications, including nuclear power, aerospace, and oil and gas. He combines techniques such as digital image correlation, electron backscatter diffraction and micromechanical testing to study fatigue crack initiation, plastic deformation and microstructural evolution in metallic and metal–ceramic materials.</p>
<p>Ben is an active member of the UBC Senate and the UBC Faculty Association, and serves as 2nd Vice-President of the Microscopy Society of Canada.</p>
<dl class="pi-links">
<dt>Research</dt>
<dd class="links"><a href="https://scholar.google.com/citations?user=Py3Jx9sAAAAJ">Google Scholar</a> <a href="https://orcid.org/0000-0001-5343-9365">ORCID</a></dd>
<dt>Profiles</dt>
<dd class="links"><a href="https://mtrl.ubc.ca/faculty/ben-britton/">UBC</a> <a href="https://profiles.imperial.ac.uk/b.britton">Imperial College London</a> <a href="https://www.grad.ubc.ca/researcher/20362-britton">UBC Graduate School</a> <a href="https://emlab.mtrl.ubc.ca/contact-us/">EM Lab</a> <a href="https://bsky.app/profile/bmatb.expmicromech.com">Bluesky</a> <a href="https://www.linkedin.com/in/prof-ben-britton/">LinkedIn</a></dd>
<dt>Email</dt>
<dd>{% include email.html who="ubc" %}</dd>
</dl>
</article>

## Principal In-fetch-igator
{: #principal-in-fetch-igator}

<article class="pi">
<img class="mugshot" src="{{ '/assets/images/people/mugshots/waffles.jpg' | relative_url }}" alt="Waffles the dog sitting on a colourful crocheted blanket with a toy" width="400" height="400" loading="lazy" decoding="async">
<h3>Waffles</h3>
<p class="role">BSc (Biscuits), MSc (Sniffing), PhD (Belly Rubs), Fellow of the Institute of Fetch</p>
<p class="position">Principal In-fetch-igator<br>Chief Morale Officer<br>Head of the Treat Characterization Service<br>Microscopist in Training (&gt;100 hrs logged at the microscope)</p>
<p>Waffles (the 🐕) keeps us entertained, and will often be found joining group activities &amp; around UBC.</p>
<p>His research uses advanced sniffing to understand the relationship between the structure, properties and disappearance rate of snacks. He is a firm believer that every sample deserves a thorough inspection, ideally at close range with the nose.</p>
<dl class="pi-links">
<dt>Research interests</dt>
<dd>Crumb detection, squirrel dynamics and the fatigue behaviour of soft toys</dd>
<dt>Techniques</dt>
<dd>Tail-wag spectroscopy, correlative napping and high-resolution begging</dd>
<dt>Office hours</dt>
<dd>Whenever there are treats</dd>
</dl>
</article>

{% for group in site.data.team %}
<h2 id="{{ group.id }}">{{ group.title }} ({{ group.people | size }})</h2>
<div class="cards team-cards">
{% for p in group.people %}<article>
{% include mugshot.html name=p.name placeholder=p.placeholder %}
<h3>{{ p.name }}</h3>
{% if p.background %}<p class="role">{{ p.background }}</p>{% endif %}
<p>{{ p.about }}</p>
{% if p.support %}<p class="support">{{ p.support }}</p>{% endif %}
{% if p.scholar or p.orcid or p.linkedin %}<p class="links">{% if p.scholar %}<a href="{{ p.scholar }}" aria-label="{{ p.name }} on Google Scholar">Google Scholar</a> {% endif %}{% if p.orcid %}<a href="https://orcid.org/{{ p.orcid }}" aria-label="{{ p.name }} on ORCID">ORCID</a> {% endif %}{% if p.linkedin %}<a href="{{ p.linkedin }}" aria-label="{{ p.name }} on LinkedIn">LinkedIn</a>{% endif %}</p>{% endif %}
</article>
{% endfor %}</div>
{% endfor %}
## Celebrating our people

Team members bring expertise that ranges from 3D and 4D electron microscopy to micromechanical testing and data analysis, and it is a pleasure to see that work recognized. Recent highlights include:

- **Graeme Francolini**, who was awarded a Vanier Canada Graduate Scholarship (2025).
- **Haroon Qaiser**, who was awarded the Theodore E. Arnold Fellowship (2026).
- **Tianbi Zhang**, who received the UBC Faculty of Applied Science Dean’s Graduate Academic Excellence Award (2026).
- **Channing Chen**, who won an NSERC Undergraduate Student Research Award (2026).

<p><a class="button" href="{{ '/people/awards/' | relative_url }}">Celebrate all of our awards</a></p>

## Who we get to work with

We are lucky to work with generous and talented people. Our researchers are co-supervised with colleagues including Professor Warren Poole at UBC and Dr Abigail Ackerman at Imperial College London, and they tackle real engineering challenges with partners such as Rio Tinto Aluminium, Ford Motor Company and Rolls-Royce. We are just as proud of our [alumni]({{ "/people/alumni/" | relative_url }}), who have gone on to universities, national laboratories, instrument companies and start-ups, and you can read more about our wider [collaborations]({{ "/collaborations/" | relative_url }}).

If you would like to join us, please see our [current opportunities]({{ "/people/opportunities/" | relative_url }}).

## Our Community

- Past members are listed on our [alumni page]({{ "/people/alumni/" | relative_url }}).
- Moments from the group’s history are collected in our [archive of group photos]({{ "/people/photos/" | relative_url }}).
- All group members are expected to follow our [Code of Conduct]({{ "/people/code-of-conduct/" | relative_url }}).

