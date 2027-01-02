---
title: "Blog"
permalink: /blog/
description: "Recent writing by Dr Ben Britton on research, academic life and materials."
related: ["/news/", "/media/", "/resources/"]
---

Recent writing from Dr Ben Britton on [Medium](https://bmatb.medium.com/) ([RSS feed](https://bmatb.medium.com/feed)).

<div class="posts">
{% for post in site.data.medium %}
<article>
<h2><a href="{{ post.url | escape }}">{{ post.title | escape }}</a></h2>
<p class="caption"><time datetime="{{ post.date }}">{{ post.date | date: "%-d %B %Y" }}</time></p>
<p>{{ post.summary | escape }}</p>
</article>
{% endfor %}
</div>

[All posts on Medium](https://bmatb.medium.com/){: .button}
