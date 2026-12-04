// 練習モード: カタカナ発音・日本語訳の表示/非表示
document.querySelectorAll('.study-tools .toggle').forEach(function (btn) {
  btn.addEventListener('click', function () {
    var on = btn.getAttribute('aria-pressed') === 'true';
    btn.setAttribute('aria-pressed', on ? 'false' : 'true');
    document.body.classList.toggle('hide-' + btn.dataset.target, on);
  });
});
// 記事一覧: レベルで絞り込み
document.querySelectorAll('.filter button').forEach(function (btn) {
  btn.addEventListener('click', function () {
    var lv = btn.dataset.level;
    document.querySelectorAll('.filter button').forEach(function (b) {
      b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
    });
    document.querySelectorAll('.post-card').forEach(function (c) {
      c.hidden = !(lv === 'all' || c.dataset.level === lv);
    });
  });
});
// 一つの音声を再生したら、他の音声は止める
document.addEventListener('play', function (e) {
  document.querySelectorAll('audio').forEach(function (a) { if (a !== e.target) a.pause(); });
}, true);
