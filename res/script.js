/* ==========================================================================
   Banikaz — Indie Plaintext Minimal Script
   Theme toggle, hash navigation, GitHub activity heatmap, project filtering
   ========================================================================== */

(function () {
    'use strict';

    // ------------------------------------------------------------------
    // 1. Theme (Light default, persisted in localStorage)
    // ------------------------------------------------------------------
    function syncThemeButton() {
        var btn = document.getElementById('themeToggle');
        if (!btn) return;
        var isDark = document.documentElement.getAttribute('data-theme') === 'dark';
        btn.textContent = isDark ? 'light' : 'dark';
    }

    window.toggleTheme = function () {
        var current = document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
        var next = current === 'dark' ? 'light' : 'dark';
        document.documentElement.setAttribute('data-theme', next);
        localStorage.setItem('site-theme', next);
        syncThemeButton();
    };

    // ------------------------------------------------------------------
    // 2. Hash-based View Switching (index.html only)
    // ------------------------------------------------------------------
    var ROUTE_ALIASES = {
        home: 'home',
        experience: 'home',
        education: 'home',
        projects: 'projects',
        writing: 'writing',
        blog: 'writing',
        cv: 'cv',
        resume: 'cv',
        contact: 'contact'
    };

    function activateView(rawRoute, updateHash) {
        var views = document.querySelectorAll('.view');
        if (!views.length) return;

        var key = (rawRoute || 'home').replace(/^#/, '').toLowerCase();
        var target = ROUTE_ALIASES[key] || 'home';

        views.forEach(function (el) {
            el.classList.toggle('active', el.id === 'view-' + target);
        });

        document.querySelectorAll('[data-nav]').forEach(function (link) {
            link.classList.toggle('active', link.getAttribute('data-nav') === target);
        });

        if (updateHash) {
            var nextHash = target === 'home' ? '' : '#' + target;
            if (window.location.hash !== nextHash) {
                history.replaceState(null, '', nextHash || window.location.pathname);
            }
        }

        if (key === 'experience' || key === 'education') {
            var anchor = document.getElementById('home-' + key);
            if (anchor) anchor.scrollIntoView({ behavior: 'smooth' });
        } else {
            window.scrollTo({ top: 0, behavior: 'auto' });
        }
    }

    window.showView = function (route, evt) {
        if (evt) evt.preventDefault();
        activateView(route, true);
    };

    window.addEventListener('hashchange', function () {
        activateView(window.location.hash, false);
    });

    // ------------------------------------------------------------------
    // 3. Toast & Clipboard
    // ------------------------------------------------------------------
    var toastTimer = null;

    function showToast(msg) {
        var el = document.getElementById('toast');
        if (!el) return;
        el.textContent = msg;
        el.classList.add('show');
        clearTimeout(toastTimer);
        toastTimer = setTimeout(function () {
            el.classList.remove('show');
        }, 2000);
    }

    window.copyText = function (text, label) {
        if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(text).then(function () {
                showToast(label || 'Copied');
            }).catch(function () {
                fallbackCopy(text, label);
            });
        } else {
            fallbackCopy(text, label);
        }
    };

    function fallbackCopy(text, label) {
        var ta = document.createElement('textarea');
        ta.value = text;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand('copy'); } catch (e) {}
        document.body.removeChild(ta);
        showToast(label || 'Copied');
    }

    // ------------------------------------------------------------------
    // 4. Live Manila Time & Schedule Status
    // ------------------------------------------------------------------
    function updateClock() {
        var el = document.getElementById('liveClock');
        if (!el) return;
        var tz = el.getAttribute('data-timezone') || 'Asia/Manila';
        var now = new Date();

        try {
            var timeStr = new Intl.DateTimeFormat('en-US', {
                timeZone: tz,
                hour: '2-digit',
                minute: '2-digit',
                hour12: false
            }).format(now);

            var statusText = '';
            var rawSched = el.getAttribute('data-schedule');
            if (rawSched) {
                var schedule = JSON.parse(rawSched);
                var hm = timeStr.split(':').map(Number);
                var mins = hm[0] * 60 + hm[1];

                for (var i = 0; i < schedule.length; i++) {
                    var slot = schedule[i];
                    var s = slot.start.split(':').map(Number);
                    var e = slot.end.split(':').map(Number);
                    var startM = s[0] * 60 + s[1];
                    var endM = e[0] * 60 + e[1];
                    var inSlot = startM < endM
                        ? (mins >= startM && mins < endM)
                        : (mins >= startM || mins < endM);
                    if (inSlot) {
                        statusText = ' (' + slot.status.toLowerCase() + ')';
                        break;
                    }
                }
            }
            var tzAbbr = el.getAttribute('data-tz-abbr') || 'UTC';
            el.textContent = timeStr + ' ' + tzAbbr + statusText;
        } catch (err) {
            el.textContent = 'UTC+8';
        }
    }

    // ------------------------------------------------------------------
    // 5. GitHub Contribution Activity Heatmap (52-week full year)
    // ------------------------------------------------------------------
    async function renderGitHubHeatmap() {
        var grid = document.getElementById('ghHeatmapGrid');
        var summary = document.getElementById('ghHeatmapSummary');
        if (!grid) return;

        var username = grid.getAttribute('data-username') || '0xb01';
        var weeks = parseInt(grid.getAttribute('data-weeks'), 10) || 52;
        var cacheKey = 'gh_contrib_v4_' + username;
        var data = null;

        try {
            var cached = sessionStorage.getItem(cacheKey);
            if (cached) data = JSON.parse(cached);
        } catch (e) {}

        if (!data) {
            try {
                var res = await fetch('https://github-contributions-api.jogruber.de/v4/' + username + '?y=last');
                if (res.ok) {
                    data = await res.json();
                    try { sessionStorage.setItem(cacheKey, JSON.stringify(data)); } catch (e) {}
                }
            } catch (err) {
                console.warn('GitHub activity fetch failed:', err);
            }
        }

        var days = (data && Array.isArray(data.contributions)) ? data.contributions : [];
        var total = 0;
        if (data && data.total) {
            total = data.total.lastYear || data.total[Object.keys(data.total)[0]] || 0;
        }

        // Fit configured weeks cleanly in the 660px column
        var maxDays = weeks * 7;
        var recent = days.length > maxDays ? days.slice(-maxDays) : days;

        grid.innerHTML = '';

        if (recent.length > 0) {
            var frag = document.createDocumentFragment();
            recent.forEach(function (day) {
                var cell = document.createElement('span');
                var lvl = Math.min(4, Math.max(0, day.level || 0));
                cell.className = 'gh-cell lvl-' + lvl;

                var dateLabel = day.date;
                try {
                    var parts = day.date.split('-');
                    var d = new Date(Number(parts[0]), Number(parts[1]) - 1, Number(parts[2]));
                    dateLabel = d.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' });
                } catch (e) {}

                cell.title = day.count > 0
                    ? day.count + ' contribution' + (day.count === 1 ? '' : 's') + ' on ' + dateLabel
                    : 'No contributions on ' + dateLabel;
                frag.appendChild(cell);
            });
            grid.appendChild(frag);

            if (summary) {
                var displayTotal = total > 0 ? total : recent.reduce(function (a, c) { return a + (c.count || 0); }, 0);
                summary.textContent = displayTotal + ' contributions in the last year';
            }
        } else {
            // Graceful empty grid when offline
            var fallback = document.createDocumentFragment();
            for (var i = 0; i < maxDays; i++) {
                var c = document.createElement('span');
                c.className = 'gh-cell lvl-0';
                fallback.appendChild(c);
            }
            grid.appendChild(fallback);
            if (summary) summary.textContent = 'github.com/' + username;
        }
    }

    // ------------------------------------------------------------------
    // 6. Live GitHub Repo Stars (cached)
    // ------------------------------------------------------------------
    async function fetchGitHubStars() {
        var nodes = document.querySelectorAll('[data-github-repo]');
        if (!nodes.length) return;

        var repoMap = {};
        nodes.forEach(function (node) {
            var slug = node.getAttribute('data-github-repo');
            if (!slug) return;
            if (!repoMap[slug]) repoMap[slug] = [];
            repoMap[slug].push(node);
        });

        var slugs = Object.keys(repoMap);
        for (var i = 0; i < slugs.length; i++) {
            var slug = slugs[i];
            var cacheKey = 'gh_repo_' + slug;
            var stars = null;

            try {
                var cached = sessionStorage.getItem(cacheKey);
                if (cached !== null) stars = Number(cached);
            } catch (e) {}

            if (stars === null) {
                try {
                    var res = await fetch('https://api.github.com/repos/' + slug, {
                        headers: { Accept: 'application/vnd.github.v3+json' }
                    });
                    if (res.ok) {
                        var json = await res.json();
                        stars = Number(json.stargazers_count || 0);
                        try { sessionStorage.setItem(cacheKey, String(stars)); } catch (e) {}
                    }
                } catch (e) {}
            }

            if (stars !== null && stars > 0) {
                repoMap[slug].forEach(function (el) {
                    el.textContent = '★ ' + stars;
                    el.title = stars + ' GitHub stars';
                });
            }
        }
    }

    // ------------------------------------------------------------------
    // 7. Projects Filtering
    // ------------------------------------------------------------------
    var currentVis = 'all';
    var currentTech = '';

    window.setVisFilter = function (vis) {
        currentVis = vis;
        document.querySelectorAll('.filter-btn').forEach(function (btn) {
            btn.classList.toggle('active', btn.getAttribute('data-vis') === vis);
        });
        window.applyProjectFilters();
    };

    window.filterProjectsByTech = function (tech) {
        currentTech = (tech || '').toLowerCase();
        activateView('projects', true);
        var notice = document.getElementById('activeTechNotice');
        var label = document.getElementById('activeTechLabel');
        if (notice && label) {
            label.textContent = 'filtered by tech: ' + tech;
            notice.classList.remove('hidden');
        }
        window.applyProjectFilters();
    };

    window.clearProjectFilters = function () {
        currentVis = 'all';
        currentTech = '';
        var input = document.getElementById('projectSearch');
        if (input) input.value = '';
        var notice = document.getElementById('activeTechNotice');
        if (notice) notice.classList.add('hidden');
        document.querySelectorAll('.filter-btn').forEach(function (btn) {
            btn.classList.toggle('active', btn.getAttribute('data-vis') === 'all');
        });
        window.applyProjectFilters();
    };

    window.applyProjectFilters = function () {
        var input = document.getElementById('projectSearch');
        var q = input ? input.value.trim().toLowerCase() : '';
        var items = document.querySelectorAll('.proj-entry');
        var visibleCount = 0;

        items.forEach(function (item) {
            var vis = item.getAttribute('data-visibility') || '';
            var tech = item.getAttribute('data-tech') || '';
            var hay = item.getAttribute('data-search') || '';

            var matchVis = currentVis === 'all' || vis === currentVis;
            var matchTech = !currentTech || tech.split(',').indexOf(currentTech) !== -1;
            var matchQuery = !q || hay.indexOf(q) !== -1;

            var show = matchVis && matchTech && matchQuery;
            item.classList.toggle('hidden', !show);
            if (show) visibleCount++;
        });

        var empty = document.getElementById('projectsEmpty');
        if (empty) empty.classList.toggle('hidden', visibleCount > 0);
    };

    // ------------------------------------------------------------------
    // 8. Lightweight Image Lightbox (Blog Posts)
    // ------------------------------------------------------------------
    window.openLightbox = function (src, alt) {
        var lb = document.getElementById('imageLightbox');
        var img = document.getElementById('lightboxImg');
        var cap = document.getElementById('lightboxCaption');
        var raw = document.getElementById('lightboxRaw');
        if (!lb || !img) return;
        img.src = src;
        img.alt = alt || '';
        if (cap) cap.textContent = alt || 'image';
        if (raw) raw.href = src;
        lb.classList.add('open');
        lb.setAttribute('aria-hidden', 'false');
    };

    window.closeLightbox = function () {
        var lb = document.getElementById('imageLightbox');
        if (!lb) return;
        lb.classList.remove('open');
        lb.setAttribute('aria-hidden', 'true');
    };

    function bindProseImages() {
        document.querySelectorAll('.prose img').forEach(function (img) {
            img.addEventListener('click', function () {
                window.openLightbox(img.src, img.alt);
            });
        });
        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape') window.closeLightbox();
        });
    }

    function bindCodeCopyButtons() {
        document.querySelectorAll('.prose pre').forEach(function (pre) {
            if (pre.querySelector('code.language-mermaid')) return;
            var code = pre.querySelector('code');
            if (!code) return;
            var btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'code-copy-btn';
            btn.textContent = 'copy';
            btn.setAttribute('aria-label', 'Copy code');
            btn.addEventListener('click', function () {
                var text = code.innerText || code.textContent || '';
                window.copyText(text, 'Code copied');
                btn.textContent = 'copied';
                setTimeout(function () { btn.textContent = 'copy'; }, 1500);
            });
            pre.appendChild(btn);
        });
    }

    // ------------------------------------------------------------------
    // 9. Contact Form (Formspree AJAX)
    // ------------------------------------------------------------------
    function bindContactForm() {
        var form = document.getElementById('contactForm');
        if (!form) return;
        form.addEventListener('submit', async function (e) {
            e.preventDefault();
            var btn = form.querySelector('button[type="submit"]');
            var orig = btn ? btn.textContent : '';
            if (btn) {
                btn.disabled = true;
                btn.textContent = 'sending...';
            }
            try {
                var res = await fetch(form.action, {
                    method: 'POST',
                    body: new FormData(form),
                    headers: { Accept: 'application/json' }
                });
                if (res.ok) {
                    form.reset();
                    showToast('Message sent');
                } else {
                    showToast('Failed to send — please email directly');
                }
            } catch (err) {
                showToast('Network error — please email directly');
            } finally {
                if (btn) {
                    btn.disabled = false;
                    btn.textContent = orig;
                }
            }
        });
    }

    // ------------------------------------------------------------------
    // Init
    // ------------------------------------------------------------------
    document.addEventListener('DOMContentLoaded', function () {
        syncThemeButton();
        if (window.location.hash) {
            activateView(window.location.hash, false);
        }
        updateClock();
        setInterval(updateClock, 60000);
        renderGitHubHeatmap();
        fetchGitHubStars();
        bindProseImages();
        bindCodeCopyButtons();
        bindContactForm();
    });
})();
