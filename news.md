---
title: "News"
permalink: /news/
---

<p>Follow us on <a href="https://bsky.app/profile/expmicromech.com">Bluesky</a>, find @bmatb on <a rel="me" href="https://mastodon.social/@bmatb">Mastodon</a>, read the <a href="{{ '/blog/' | relative_url }}">blog</a> or browse the <a href="{{ '/news-archive/' | relative_url }}">news archive</a>.</p>

<script src="https://cdn.jsdelivr.net/npm/bsky-embed@0.0.5/dist/bsky-embed.es.js" async></script>
<div class="feed"><bsky-embed username="expmicromech.com" limit="10"></bsky-embed></div>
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
