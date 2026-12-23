// Builds contact addresses only when a visitor clicks, so they are not in the page source.
(function () {
  var keys = {
    ubc: [104,106,53,106,105,124,71,117,118,123,123,112,121,105,53,117,108,105],
    imperial: [114,124,53,106,104,53,115,104,112,121,108,119,116,112,71,117,118,123,123,112,121,105,53,105]
  };
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('button[data-contact]');
    if (!b || !e.isTrusted) return;
    var address = keys[b.getAttribute('data-contact')].map(function (n) { return String.fromCharCode(n - 7); }).reverse().join('');
    var link = document.createElement('a');
    link.href = 'mail' + 'to:' + address;
    var label = b.getAttribute('data-label');
    link.textContent = label ? label + ' (' + address + ')' : address;
    b.replaceWith(link);
    link.focus();
  });
})();
