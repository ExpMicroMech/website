// Lists recent Bluesky posts in any element with data-bsky-limit.
(function () {
  var box = document.querySelector('[data-bsky-limit]');
  if (!box) return;
  var limit = Number(box.getAttribute('data-bsky-limit'));
  var url = 'https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed?actor=expmicromech.com&filter=posts_no_replies&limit=' + limit;

  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text) node.textContent = text;
    return node;
  }
  function anchor(href, text) {
    var a = el('a', '', text);
    if (/^https?:\/\//.test(href)) a.href = href;
    return a;
  }
  // Bluesky marks links by byte position in the UTF-8 text.
  function body(record) {
    var p = el('p', 'post-text');
    var bytes = new TextEncoder().encode(record.text);
    var decode = function (a, b) { return new TextDecoder().decode(bytes.slice(a, b)); };
    var at = 0;
    (record.facets || []).slice().sort(function (a, b) { return a.index.byteStart - b.index.byteStart; }).forEach(function (facet) {
      var link = facet.features.filter(function (f) { return f.uri; })[0];
      var start = facet.index.byteStart, end = facet.index.byteEnd;
      if (!link || start < at) return;
      p.append(decode(at, start), anchor(link.uri, decode(start, end)));
      at = end;
    });
    p.append(decode(at));
    return p;
  }

  fetch(url).then(function (r) { return r.json(); }).then(function (data) {
    var posts = data.feed.slice(0, limit).map(function (item) {
      var post = item.post;
      var article = el('article');
      var date = new Date(post.record.createdAt).toLocaleDateString('en-CA', { year: 'numeric', month: 'long', day: 'numeric' });
      var meta = el('p', 'caption', date + (item.reason && item.reason.by ? ', reposted from @' + post.author.handle : '') + ' · ');
      meta.append(anchor('https://bsky.app/profile/' + post.author.handle + '/post/' + post.uri.split('/').pop(), 'View on Bluesky'));
      article.append(meta, body(post.record));
      var embed = post.embed || {};
      var media = embed.media || embed;
      if (media.images && media.images[0]) {
        var img = el('img');
        img.src = media.images[0].thumb;
        img.alt = media.images[0].alt || '';
        img.loading = 'lazy';
        article.append(img);
      } else if (media.external) {
        var more = el('p');
        more.append(anchor(media.external.uri, media.external.title || media.external.uri));
        article.append(more);
      }
      return article;
    });
    if (posts.length) box.replaceChildren.apply(box, posts);
  }).catch(function () { /* keep the fallback link */ });
}());
