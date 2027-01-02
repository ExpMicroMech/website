---
permalink: /data/
title: "Open research data"
heading: "Data"
description: "Open EBSD, diffraction, microscopy and micromechanics datasets from Ben Britton and the group, with example data to try and notes on reuse."
related: ["/software/", "/publications/", "/research/"]
---

{% assign section = site.data.pubs | where: "id", "data" | first %}{% assign datasets = section.items | where_exp: "p", "p.journal == 'Zenodo'" %}{% assign years = datasets | group_by: "year" | sort: "name" | reverse %}

<nav class="page-index" aria-label="On this page">
<a href="#try">Data to try</a>
<a href="#reach">Reach and reuse</a>
<a href="#all">All datasets ({{ datasets.size }})</a>
<a href="#reuse">Reusing our data</a>
<a href="#manage">How we manage data</a>
</nav>

<p class="lead">We share data so that others can test our ideas, learn from them and build on them. If you use something here, we would love to hear what you did with it.</p>

## Data to try
{: #try}

New to EBSD analysis, or testing your own code? These are good places to start.

- [AstroEBSD superalloy example](https://doi.org/10.5281/zenodo.3737987): EBSD patterns and EDS spectra from a superalloy, with an example analysis. A compressed version of the [full data bundle](https://doi.org/10.5281/zenodo.3617455).
- [Deformed iron, with MTEX scripts](https://doi.org/10.5281/zenodo.1434868): example data and scripts, including geometrically necessary dislocation content.
- [Undeformed silicon EBSD dataset](https://doi.org/10.5281/zenodo.3459415) and [silicon Kikuchi patterns at 15 kV](https://doi.org/10.5281/zenodo.2565061): a well-understood material for testing pattern analysis.
- [TrueEBSD data](https://doi.org/10.5281/zenodo.4282885): for correcting spatial distortions in EBSD maps. For current code, see the [software page]({{ '/software/' | relative_url }}).

## Reach and reuse
{: #reach}

Since 2015, we and our collaborators have released {{ datasets.size }} open data records on Zenodo. By 30 December 2026, these had about 13,900 unique downloads.

People we have never worked with have put our data to use:

- Pauli Lehto at Aalto University, Finland, used our iron and titanium maps to demonstrate [a new way of mapping deformation inside grains](https://doi.org/10.1016/j.ultramic.2021.113203).
- Grace Magny-Fokam, from Chesapeake Math and IT Academy in the USA, worked with researchers at Johns Hopkins University to [test an algorithm that generates grain structures](https://arxiv.org/abs/2311.12272) (preprint), using our deformed iron map as a reference.

## All datasets
{: #all}

Datasets and data bundles deposited on Zenodo, newest first.

<p class="years">{% for y in years %}<a href="#data-{{ y.name }}">{{ y.name }}</a> {% endfor %}</p>

{% for y in years %}
<h3 id="data-{{ y.name }}">{{ y.name }}</h3>
<ul class="pubs">
{% for p in y.items %}<li class="pub">
<p class="cite">{% for a in p.authors %}{% if p.trainees contains a %}<strong>{{ a }}</strong>{% else %}{{ a }}{% endif %}{% unless forloop.last %}, {% endunless %}{% endfor %}, <span class="title">“{{ p.title }}”</span></p>
<p class="refs">{% if p.doi %}<a href="https://doi.org/{{ p.doi }}" aria-label="View on Zenodo: {{ p.title | strip_html | escape }}">View on Zenodo</a>{% else %}<a href="{{ p.url }}" aria-label="View on Zenodo: {{ p.title | strip_html | escape }}">View on Zenodo</a>{% endif %}{% for l in p.links %} <a href="{{ l.url | relative_url }}" aria-label="{{ l.label }}: {{ p.title | strip_html | escape }}">{{ l.label }}</a>{% endfor %}</p>
</li>
{% endfor %}</ul>
{% endfor %}

Names of group trainees are shown in **bold**.

## Reusing our data
{: #reuse}

- Check the licence on each Zenodo record before you reuse it, as terms can differ between datasets.
- Please cite the dataset using its DOI, and cite the related paper where there is one.
- Some data cannot be shared openly, for example where it is commercially sensitive or belongs to a partner.

## How we manage data
{: #manage}

Our [data storage and management guide]({{ '/assets/files/ExpMicroMech-Data-Storage-and-Management.docx' | relative_url }}) sets out how we name, store, back up, keep and share research data. If you have a question about a dataset, please [get in touch]({{ '/collaborations/' | relative_url }}).
