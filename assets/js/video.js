// Videos show a still image; the YouTube player only loads when someone presses play.
document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('a.video-play');
  if (!a || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  e.preventDefault();
  var f = document.createElement('iframe');
  f.src = 'https://www.youtube-nocookie.com/embed/' + a.dataset.video + '?autoplay=1&rel=0';
  f.title = a.dataset.title;
  f.allow = 'autoplay; accelerometer; encrypted-media; gyroscope; picture-in-picture';
  f.allowFullscreen = true;
  a.replaceWith(f);
  f.focus();
});
