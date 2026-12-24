---
permalink: /search/
title: "Search"
description: "Search the Experimental Micromechanical Characterization Research Group website: research, publications, people, data, software and news."
sitemap: false
---

<link href="{{ '/pagefind/pagefind-component-ui.css' | relative_url }}" rel="stylesheet">
<script src="{{ '/pagefind/pagefind-component-ui.js' | relative_url }}" type="module"></script>

<pagefind-config bundle-path="{{ '/pagefind/' | relative_url }}" base-url="{{ '/' | relative_url }}"></pagefind-config>
<div id="search">
<pagefind-input placeholder="Search the site" autofocus></pagefind-input>
<pagefind-summary></pagefind-summary>
<pagefind-results hide-images></pagefind-results>
</div>
<noscript><p>Search needs JavaScript. You can also browse using the menu above.</p></noscript>
<script>
window.addEventListener('DOMContentLoaded', function () {
  var q = new URLSearchParams(location.search).get('q');
  if (q && window.PagefindComponents) window.PagefindComponents.getInstanceManager().getInstance('default').triggerSearch(q);
});
</script>
