// Renders the "other games" grid from assets/itch-games.json,
// which a scheduled GitHub Action refreshes from soaringgames.itch.io.
(function () {
    var section = document.getElementById('other-games');
    var grid = document.getElementById('other-games-grid');
    if (!section || !grid) return;

    fetch('assets/itch-games.json')
        .then(function (r) { return r.ok ? r.json() : []; })
        .then(function (games) {
            games.forEach(function (g) {
                var a = document.createElement('a');
                a.className = 'other-game';
                a.href = g.url;

                var thumb = document.createElement('div');
                thumb.className = 'other-game-thumb';
                if (g.cover) {
                    var img = document.createElement('img');
                    img.src = g.cover;
                    img.alt = '';
                    img.loading = 'lazy';
                    thumb.appendChild(img);
                }
                a.appendChild(thumb);

                var title = document.createElement('div');
                title.className = 'other-game-title';
                title.textContent = g.title;
                a.appendChild(title);

                grid.appendChild(a);
            });
            if (games.length) section.hidden = false;
        })
        .catch(function () {});
})();
