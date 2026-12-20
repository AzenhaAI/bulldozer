
// Instagram block: /api/social (Worker reads the Graph API daily; ↻ reads now).
(function () {
  var $ = function (id) { return document.getElementById(id); };
  if (!$("ig-card")) return;
  var esc = function (x) { return String(x == null ? "" : x).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var n = function (x) { return x == null ? "—" : Number(x).toLocaleString("en"); };
  var d = function (iso) { return iso ? iso.slice(5, 10).replace("-", ".") + " " + iso.slice(11, 16) : ""; };
  function tile(k, v, sub) { return '<div class="tile" style="cursor:default"><div class="k">' + esc(k) + '</div><div class="v">' + v + '</div><div class="d flat">' + (sub || "") + "</div></div>"; }
  function render(s) {
    var a = s.account || {}, h = s.history || [], posts = s.posts || [];
    var prev = h.length > 7 ? h[h.length - 8].followers : (h.length ? h[0].followers : null);
    var df = prev == null || a.followers == null ? "" : (a.followers - prev >= 0 ? "+" : "") + (a.followers - prev) + " vs " + (h.length > 7 ? "7 days ago" : "first reading");
    var reels = posts.filter(function (p) { return p.type === "Reel"; }), feed = posts.filter(function (p) { return p.type !== "Reel"; });
    var avg = function (arr) { var v = arr.map(function (p) { return p.views; }).filter(function (x) { return x != null; }); return v.length ? Math.round(v.reduce(function (x, y) { return x + y; }, 0) / v.length) : null; };
    var best = posts.slice().sort(function (x, y) { return (y.views || 0) - (x.views || 0); })[0];
    var saves = posts.reduce(function (t, p) { return t + (p.saved || 0) + (p.shares || 0); }, 0);
    $("ig-kpis").innerHTML = tile("Followers", n(a.followers), esc(df)) + tile("Avg views · Reels", n(avg(reels)), reels.length + " Reels") +
      tile("Avg views · feed posts", n(avg(feed)), feed.length + " posts") + tile("Saves + shares", n(saves), "last " + posts.length + " posts") +
      tile("Best post", n(best && best.views), best ? esc(best.caption.slice(0, 40)) : "");
    var max = Math.max.apply(null, posts.map(function (p) { return p.views || 0; }).concat([1]));
    $("ig-posts").innerHTML = '<table><tr><th class="t">Post</th><th>Type</th><th>Out</th><th>Views</th><th>Reach</th><th>Likes</th><th>Com.</th><th>Saves</th><th>Shares</th></tr>' +
      posts.map(function (p) { return '<tr><td class="t">' + (p.url ? '<a href="' + esc(p.url) + '" target="_blank" rel="noopener">' + esc(p.caption || "(no caption)") + "</a>" : esc(p.caption)) +
        "</td><td>" + p.type + "</td><td>" + d(p.at) + "</td><td>" + n(p.views) + '<span class="bar" style="width:' + Math.round(60 * (p.views || 0) / max) + 'px"></span></td><td>' + n(p.reach) + "</td><td>" + n(p.likes) +
        "</td><td>" + n(p.comments) + "</td><td>" + n(p.saved) + "</td><td>" + n(p.shares) + "</td></tr>"; }).join("") + "</table>";
    $("ig-others").innerHTML = '<table><tr><th class="t">Account · post</th><th>Type</th><th>Out</th><th>Likes</th><th>Com.</th></tr>' +
      (s.others || []).map(function (o) {
        if (o.error) return '<tr><td class="t"><b>@' + esc(o.username) + '</b> <span class="meta">' + esc(o.error) + "</span></td><td></td><td></td><td></td><td></td></tr>";
        return '<tr><td class="t"><b>@' + esc(o.username) + '</b> <span class="meta">' + n(o.followers) + " followers</span></td><td></td><td></td><td></td><td></td></tr>" +
          (o.posts || []).map(function (p) { return '<tr><td class="t">' + (p.url ? '<a href="' + esc(p.url) + '" target="_blank" rel="noopener">' + esc(p.caption || "(no caption)") + "</a>" : esc(p.caption)) +
            "</td><td>" + p.type + "</td><td>" + d(p.at) + "</td><td>" + n(p.likes) + "</td><td>" + n(p.comments) + "</td></tr>"; }).join("");
      }).join("") + "</table>";
    $("ig-sub").textContent = "@" + (a.username || "azenha.ai") + " · read " + (s.generated || "").slice(0, 16).replace("T", " ") + " UTC · once a day from the Instagram API";
  }
  function load() {
    fetch("/api/social", { credentials: "same-origin", cache: "no-store" }).then(function (r) { return r.json(); }).then(function (s) {
      if (s.error) { $("ig-posts").innerHTML = '<p class="def">' + esc(s.error) + ". Press “Read now” once the token is set.</p>"; return; }
      render(s);
    }).catch(function () { $("ig-posts").innerHTML = '<p class="def">Could not load Instagram data.</p>'; });
  }
  $("ig-refresh").addEventListener("click", function () {
    var b = this; b.disabled = true; b.textContent = "Reading…";
    fetch("/api/social", { method: "POST", credentials: "same-origin", headers: { "x-admin": "1" } }).then(function (r) { return r.json(); })
      .then(function (r) { b.textContent = r.ok ? "✓ Read" : "✗ " + (r.error || "failed"); load(); })
      .catch(function () { b.textContent = "✗ failed"; }).finally(function () { setTimeout(function () { b.disabled = false; b.textContent = "↻ Read now"; }, 4000); });
  });
  load();
})();
