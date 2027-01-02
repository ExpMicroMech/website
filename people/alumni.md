---
title: "Alumni"
heading: "Alumni and Former Group Members"
permalink: /people/alumni/
description: "Former students, postdocs and visitors of the group, and where they have gone next."
related: ["/people/", "/people/awards/", "/people/opportunities/"]
---

People who have studied, worked or visited with us, with their institution during that time.

If you are listed here, you can ask for your information to be updated or removed: {% include email.html who="ubc" label="email Dr Ben Britton" %}.<noscript> Contact details are on Ben’s <a href="https://mtrl.ubc.ca/faculty/ben-britton/">UBC profile</a>.</noscript> See our [privacy page]({{ '/privacy/' | relative_url }}).
{: .note}

{::options toc_levels="2" /}

* TOC
{:toc}

{% for group in site.data.alumni %}
## {{ group.title }} ({{ group.people | size }}) {#{{ group.id }}}

<div class="cards people">
{% for p in group.people %}<article>
<h3>{{ p.name }}</h3>
<p class="role">{{ p.role }}{% if p.years %} · {{ p.years }}{% endif %}</p>
<p class="inst">{{ p.institution }}</p>
{% if p.about %}<p>{{ p.about }}</p>{% endif %}
{% if p.now or p.link or p.thesis %}<p class="now">{% if p.now %}<strong>{% if p.now contains "Continued" or p.now contains "Went on" %}Next:{% else %}Now:{% endif %}</strong> {{ p.now }}{% endif %}{% if p.link %} <a href="{% if p.link contains 'http' %}{{ p.link }}{% else %}{{ p.link | relative_url }}{% endif %}" aria-label="{{ p.label }}: {{ p.name }}">{{ p.label }}</a>{% endif %}{% if p.thesis %} <a href="{{ p.thesis }}" aria-label="Thesis: {{ p.name }}">Thesis</a>{% endif %}</p>{% endif %}
</article>
{% endfor %}</div>
{% endfor %}
