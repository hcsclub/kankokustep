// 練習モード: カタカナ発音・日本語訳の表示/非表示
document.querySelectorAll('.study-tools .toggle').forEach(function (btn) {
  btn.addEventListener('click', function () {
    var on = btn.getAttribute('aria-pressed') === 'true';
    btn.setAttribute('aria-pressed', on ? 'false' : 'true');
    document.body.classList.toggle('hide-' + btn.dataset.target, on);
  });
});
// 記事一覧: レベルで絞り込み + ページ分け（記事はすべてHTMLにあり、JSで表示だけを切り替える）
(function () {
  var list = document.querySelector('.post-list[data-per-page]');
  var pager = document.querySelector('.pager');
  var buttons = document.querySelectorAll('.filter button');
  if (!list) return;
  var perPage = parseInt(list.dataset.perPage, 10) || 10;
  var cards = Array.prototype.slice.call(list.querySelectorAll('.post-card'));
  var level = 'all';

  function pageFromUrl() {
    var n = parseInt(new URLSearchParams(location.search).get('page'), 10);
    return n > 0 ? n : 1;
  }
  function urlFor(n) {
    var q = new URLSearchParams(location.search);
    if (n > 1) q.set('page', n); else q.delete('page');
    var s = q.toString();
    return location.pathname + (s ? '?' + s : '');
  }
  function link(label, n, cls, current) {
    var a = document.createElement('a');
    a.href = urlFor(n);
    a.textContent = label;
    a.className = cls;
    a.dataset.page = n;
    if (current) a.setAttribute('aria-current', 'page');
    return a;
  }
  function render(page) {
    var shown = cards.filter(function (c) { return level === 'all' || c.dataset.level === level; });
    var pages = Math.max(1, Math.ceil(shown.length / perPage));
    if (page > pages) page = pages;
    cards.forEach(function (c) { c.hidden = true; });
    shown.slice((page - 1) * perPage, page * perPage).forEach(function (c) { c.hidden = false; });
    if (!pager) return;
    pager.innerHTML = '';
    pager.hidden = pages < 2;
    if (pages < 2) return;
    if (page > 1) pager.appendChild(link('← 前へ', page - 1, 'prev'));
    for (var i = 1; i <= pages; i++) pager.appendChild(link(String(i), i, 'num', i === page));
    if (page < pages) pager.appendChild(link('次へ →', page + 1, 'next'));
  }

  buttons.forEach(function (btn) {
    btn.addEventListener('click', function () {
      level = btn.dataset.level;
      buttons.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      history.replaceState(null, '', urlFor(1));
      render(1);
    });
  });
  if (pager) pager.addEventListener('click', function (e) {
    var a = e.target.closest('a[data-page]');
    if (!a) return;
    e.preventDefault();
    var n = parseInt(a.dataset.page, 10);
    history.pushState(null, '', urlFor(n));
    render(n);
    (document.querySelector('.filter') || list).scrollIntoView({ block: 'start' });
  });
  window.addEventListener('popstate', function () { render(pageFromUrl()); });
  render(pageFromUrl());
})();
// 一つの音声を再生したら、他の音声は止める
document.addEventListener('play', function (e) {
  document.querySelectorAll('audio').forEach(function (a) { if (a !== e.target) a.pause(); });
}, true);
