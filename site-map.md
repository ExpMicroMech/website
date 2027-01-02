---
title: "All pages"
permalink: /site-map/
description: "Every page on the ExpMicroMech website, grouped by section, with a short description of each."
---

<p class="lead">Everything on this site, in one place. You can also <a href="{{ '/search/' | relative_url }}">search</a>.</p>

<div class="sitemap-page">
{% for item in site.data.navigation %}{% if item.url != "/" and item.url != "/search/" %}
<section>
<h2><a href="{{ item.url | relative_url }}">{{ item.title }}</a></h2>
<ul>
{% if item.children %}{% for child in item.children %}{% assign p = site.pages | where: "url", child.url | first %}<li><a href="{{ child.url | relative_url }}">{{ child.title }}</a><span>{{ p.description }}</span></li>
{% if child.url == "/research/ebsd/" %}<li><a href="{{ '/research/ebsd/ebsd2019/' | relative_url }}">EBSD 2019 Workshop</a><span>Archived scripts, example data and reading from the workshop.</span></li>
{% endif %}{% endfor %}{% else %}{% assign p = site.pages | where: "url", item.url | first %}<li><a href="{{ item.url | relative_url }}">{{ p.heading | default: p.title }}</a><span>{{ p.description }}</span></li>{% endif %}
</ul>
</section>
{% endif %}{% endfor %}
<section>
<h2>Site information</h2>
<ul>
<li><a href="{{ '/accessibility/' | relative_url }}">Accessibility</a><span>How to report a problem or ask for another format.</span></li>
<li><a href="{{ '/privacy/' | relative_url }}">Privacy</a><span>What the site collects, and how to ask for a correction or removal.</span></li>
</ul>
</section>
</div>
