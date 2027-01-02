window.addEventListener('DOMContentLoaded', function () {
  var q = new URLSearchParams(location.search).get('q');
  if (q && window.PagefindComponents) window.PagefindComponents.getInstanceManager().getInstance('default').triggerSearch(q);
});
