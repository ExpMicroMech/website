---
title: "Useful links"
heading: "Useful links"
permalink: /resources/
description: "Useful external links on doing research well, sharing it, and materials and energy."
related: ["/teaching/", "/research/resources/"]
---

<p class="lead">Links we have found useful, on doing research well, sharing it clearly, and the materials and energy questions we care about.</p>

<ul class="jump">
{% for s in site.data.resources %}<li><a href="#{{ s.id }}">{{ s.title }}</a></li>
{% endfor %}</ul>

{% for s in site.data.resources %}
<h2 id="{{ s.id }}">{{ s.title }}</h2>
<p>{{ s.intro }}</p>
<div class="cards res">
{% for c in s.cards %}<article>
<h3>{{ c.title }}</h3>
<ul>
{% for l in c.links %}<li><a href="{% if l.url contains '://' %}{{ l.url }}{% else %}{{ l.url | relative_url }}{% endif %}">{{ l.title }}</a>{% if l.note %} <span>{{ l.note }}</span>{% endif %}</li>
{% endfor %}</ul>
</article>
{% endfor %}</div>
{% endfor %}
