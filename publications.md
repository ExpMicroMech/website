---
permalink: /publications/
class: publications
description: "Peer-reviewed papers, preprints, theses, data and software on EBSD, electron microscopy and micromechanics from Ben Britton and the group."
related: ["/research/", "/research/modelling/", "/news/"]
title: "Publications"
---

{% assign number = 0 %}{% for s in site.data.pubs %}{% if s.numbering == "journal" %}{% assign number = number | plus: s.items.size %}{% endif %}{% endfor %}
<picture class="wordcloud">
<source media="(max-width:600px)" srcset="{{ '/assets/images/wordcloud-narrow.webp' | relative_url }}" width="900" height="820">
<img src="{{ '/assets/images/wordcloud-wide.webp' | relative_url }}" width="2000" height="620" alt="Word cloud of our publication titles and abstracts. The largest words include deformation, EBSD, microstructure, grain, slip, dislocation, pattern, alloy, strain, phase and stress.">
</picture>

<nav class="page-index" aria-label="On this page">
{% assign listed = false %}{% for s in site.data.pubs %}{% if s.numbering == "journal" %}{% unless listed %}<a href="#peer-reviewed">Peer reviewed ({{ number }})</a>
{% assign listed = true %}{% endunless %}{% elsif s.id != "limbo" %}<a href="#{{ s.id }}">{% case s.id %}{% when "under-review" %}Under review{% when "conference" %}Conference{% else %}{{ s.title }}{% endcase %} ({{ s.items.size }})</a>
{% endif %}{% endfor %}</nav>

<p class="lead">Our papers, data, software, reports and theses. We share our work so that others can test it, use it and build on it.</p>

Some of our tools and intellectual property are private or commercially sensitive, so we can't release them.

**Reusing our work:** please cite the published version, and check each paper's licence (often on its first page) before reusing text or figures.

- **CC BY:** reuse and adapt, with credit and a note of any changes.
- **NC** in the licence means no commercial use; **ND** means no sharing of changed versions.
- **No licence shown:** you will usually need the publisher's permission.

Accepted manuscripts from Elsevier journals are shared under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). Author versions may differ from the published paper, and some PDFs here have compressed figures, so use the publisher's copy for full quality. No PDF? Try the Spiral, UBC cIRcle or arXiv links under the paper.

**Data:** links marked Data go to the matching dataset on Zenodo. All our datasets are listed on the [data page]({{ '/data/' | relative_url }}).

**More listings:** [Google Scholar](https://scholar.google.com/citations?user=Py3Jx9sAAAAJ&hl=en), [Scopus](https://www.scopus.com/authid/detail.url?authorId=26423529100), [ORCID](https://orcid.org/0000-0001-5343-9365) and [OpenAlex](https://openalex.org/authors/A5045775938).

<p>Group trainees are shown in <strong>bold</strong>.</p>

{% assign number = 0 %}{% for s in site.data.pubs %}{% if s.numbering == "journal" %}{% assign number = number | plus: s.items.size %}{% endif %}{% endfor %}
{% for s in site.data.pubs %}
{% if s.numbering == "journal" %}{% unless peer %}{% assign peer = true %}
<h2 id="peer-reviewed">Peer Reviewed Papers</h2>
<p class="years">{% for y in site.data.pubs %}{% if y.numbering == "journal" %}<a href="#{{ y.id }}">{{ y.title }}</a> {% endif %}{% endfor %}</p>
{% endunless %}<h3 id="{{ s.id }}">{{ s.title }}</h3>
{% else %}<h2 id="{{ s.id }}">{{ s.title }}</h2>
{% endif %}{% if s.note %}<p>{{ s.note }}</p>{% endif %}
{% if s.id == "data" %}<p>See the <a href="{{ '/data/' | relative_url }}">data page</a> for example datasets to try and notes on reuse.</p>{% elsif s.id == "software" %}<p>See the <a href="{{ '/software/' | relative_url }}">software page</a> for what each tool does and how to cite it.</p>{% endif %}
{% if s.numbering == "own" %}{% assign own = s.items.size %}{% endif %}
<ul class="pubs">
{% for p in s.items %}<li class="pub">
{% if s.id == "software" %}<p class="cite"><strong>{{ p.title }}</strong>: {{ p.about }}</p>
<p class="refs"><a href="{{ p.url }}" aria-label="View on GitHub: {{ p.title | escape }}">View on GitHub</a></p>
{% else %}<p class="cite">{% if s.numbering == "journal" %}<span class="num">{{ number }}.</span> {% assign number = number | minus: 1 %}{% elsif s.numbering == "own" %}<span class="num">{{ own }}.</span> {% assign own = own | minus: 1 %}{% elsif p.n %}<span class="num">{{ p.n }}.</span> {% endif %}{% for a in p.authors %}{% if p.trainees contains a %}<strong>{{ a }}</strong>{% else %}{{ a }}{% endif %}{% unless forloop.last %}, {% endunless %}{% endfor %}, <span class="title">“{{ p.title }}”</span>, {% if s.id == "data" or s.id == "theses" or p.plain_venue %}{{ p.journal }}{% else %}<em class="venue">{{ p.journal }}</em>{% endif %}{% if p.year %} ({{ p.year }}){% endif %}{% if p.note %}. {{ p.note }}{% endif %}</p>
{% if p.preprint or p.doi or p.url or p.links or p.author_pdf %}<p class="refs">{% if p.author_pdf %}<a href="{{ p.author_pdf | relative_url }}" aria-label="PDF (author version): {{ p.title | strip_html | escape }}">PDF (author version)</a> {% endif %}{% if p.pdf %}<a href="{{ p.pdf | relative_url }}" aria-label="PDF: {{ p.title | strip_html | escape }}">PDF</a> {% if p.show_licence %}<a href="https://creativecommons.org/licenses/by/4.0/" rel="license" aria-label="CC BY 4.0 licence: {{ p.title | strip_html | escape }}">CC BY</a> {% endif %}{% endif %}{% if p.preprint %}<a href="{{ p.preprint }}">preprint</a> {% endif %}{% if p.doi %}{% assign prefix = p.doi | split: '/' | first %}{% assign label = "Read at publisher" %}{% if p.licence and p.pdf == nil %}{% assign label = "Free at publisher" %}{% endif %}{% if prefix == "10.14288" %}{% assign label = "UBC cIRcle copy" %}{% elsif prefix == "10.25560" %}{% assign label = "Spiral copy" %}{% elsif prefix == "10.5281" %}{% assign label = "View on Zenodo" %}{% elsif prefix == "10.17605" %}{% assign label = "View on OSF" %}{% elsif prefix == "10.2139" or prefix == "10.1101" %}{% assign label = "Read preprint" %}{% if p.preprint %}{% assign label = nil %}{% endif %}{% endif %}{% if label %}<a href="https://doi.org/{{ p.doi | replace: '<', '%3C' | replace: '>', '%3E' }}" aria-label="{{ label }}: {{ p.title | strip_html | escape }}">{{ label }}</a> {% endif %}{% endif %}{% if p.url %}<a href="{{ p.url }}" aria-label="Read at publisher: {{ p.title | strip_html | escape }}">Read at publisher</a> {% endif %}{% for l in p.links %}<a href="{{ l.url | relative_url }}" aria-label="{{ l.label }}: {{ p.title | strip_html | escape }}">{{ l.label }}</a> {% endfor %}</p>{% endif %}{% if p.pdf_note %}<p class="cite"><small>{{ p.pdf_note }}</small></p>{% endif %}
{% endif %}</li>
{% endfor %}</ul>
{% endfor %}
