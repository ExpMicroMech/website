// Shows a short summary of the newest Bluesky post on the home page.
(function () {
  var box = document.getElementById('top-news');
  if (!box) return;
  var url = 'https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed?actor=expmicromech.com&filter=posts_no_replies&limit=1';
  fetch(url).then(function (r) { return r.json(); }).then(function (data) {
    var post = data.feed[0].post;
    var text = post.record.text.replace(/\s+/g, ' ').trim();
    if (!text) return;
    if (text.length > 220) text = text.slice(0, 220).replace(/\s+\S*$/, '') + '…';
    var date = new Date(post.record.createdAt).toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
    var meta = document.createElement('p');
    meta.className = 'caption';
    meta.textContent = date + ' on Bluesky';
    var body = document.createElement('p');
    body.textContent = text;
    var link = document.createElement('a');
    link.href = 'https://bsky.app/profile/' + post.author.handle + '/post/' + post.uri.split('/').pop();
    link.textContent = 'Read the post';
    var more = document.createElement('p');
    more.appendChild(link);
    box.replaceChildren(meta, body, more);
  }).catch(function () { /* keep the fallback text */ });
}());
