// ICAD project page: the comparison widget, the two bar charts, and small page behaviours.
// Every plotted value comes from assets/data.js (written by python -m tsad.paper.site).
(function () {
    const D = window.ICAD, NS = 'http://www.w3.org/2000/svg';
    const C = { ours: '#2b6cb0', variant: '#8fb8de', base: '#d68a3c', ink: '#1a2230', ink2: '#475569', ink3: '#64748b', grid: '#e6eaf0' };
    function el(tag, a, p, txt) {
        const e = document.createElementNS(NS, tag);
        for (const k in a) e.setAttribute(k, a[k]);
        if (txt !== undefined) e.textContent = txt;
        if (p) p.appendChild(e);
        return e;
    }

    // ---- numbers in the text ----
    document.querySelectorAll('[data-fill]').forEach(e => {
        const v = e.dataset.fill.split('.').reduce((o, k) => o[k], D);
        e.textContent = Number(v).toFixed(e.dataset.digits === undefined ? 3 : Number(e.dataset.digits));
    });

    // ---- comparison widget: two queries x two references, the model's real outputs ----
    (function () {
        const svg = document.getElementById('cmp-svg'), ex = D.examples;
        const all = Object.values(ex).flatMap(c => [c.query, c.own.reference, c.unrelated.reference]).flat();
        const range = [Math.min(...all), Math.max(...all)];
        const sel = { query: 'normal', ref: 'own' };
        const view = s => ({ query: ex[s.query].query, ref: ex[s.query][s.ref].reference, prob: ex[s.query][s.ref].p, label: ex[s.query].label,
                             labelShow: 1, name: s.ref === 'own' ? 'Its own series' : 'Another process', alert: s.ref !== 'own' });
        let cur = view(sel), raf = 0;
        const still = v => Compare.draw(svg, { range, query: v.query, ref: v.ref, prob: v.prob, label: v.label, labelShow: 1, queryShow: 1, refShow: 1, reveal: 1, refName: v.name, refAlert: v.alert });
        function go() {
            const from = cur, to = view(sel), t0 = performance.now();
            cur = to;
            cancelAnimationFrame(raf);
            if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return still(to);
            (function step(now) {
                const x = Math.min(1, (now - t0) / 500), t = x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2;
                Compare.draw(svg, { range, query: from.query, query2: to.query, qmix: t, ref: from.ref, ref2: to.ref, mix: t,
                                    prob: from.prob.map((v, i) => v + (to.prob[i] - v) * t), label: t < 0.5 ? from.label : to.label, labelShow: Math.abs(2 * t - 1),
                                    queryShow: 1, refShow: 1, reveal: 1, refName: t < 0.5 ? from.name : to.name, refAlert: t < 0.5 ? from.alert : to.alert });
                if (x < 1) raf = requestAnimationFrame(step); else still(to);
            })(t0);
        }
        document.querySelectorAll('#cmp-widget .seg').forEach(seg => seg.addEventListener('click', e => {
            const b = e.target.closest('.seg-btn');
            if (!b || b.classList.contains('active')) return;
            seg.querySelectorAll('.seg-btn').forEach(x => x.classList.toggle('active', x === b));
            sel[seg.dataset.key] = b.dataset.value;
            go();
        }));
        still(cur);
    })();

    // ---- grouped bars ----
    const tip = document.getElementById('tooltip');
    function hover(node, html) {
        node.addEventListener('mousemove', e => { tip.innerHTML = html; tip.classList.add('show'); tip.style.left = Math.min(e.clientX + 14, innerWidth - 290) + 'px'; tip.style.top = e.clientY + 14 + 'px'; });
        node.addEventListener('mouseleave', () => tip.classList.remove('show'));
    }
    // groups: [{ label, bars: [{ v, lo, hi, color, name, dark }], dash }]
    function bars(svg, groups, W, H) {
        const x0 = 46, x1 = W - 8, y0 = 14, y1 = H - 34, top = 0.8;
        const Y = v => y1 - v / top * (y1 - y0), gw = (x1 - x0) / groups.length;
        for (let v = 0; v <= top + 1e-9; v += 0.2) {
            el('line', { x1: x0, y1: Y(v), x2: x1, y2: Y(v), stroke: C.grid }, svg);
            el('text', { x: x0 - 8, y: Y(v) + 5, 'font-size': 14, 'text-anchor': 'end', fill: C.ink3 }, svg, v.toFixed(1));
        }
        el('text', { x: 14, y: (y0 + y1) / 2, 'font-size': 15, 'text-anchor': 'middle', fill: C.ink2, transform: `rotate(-90 14 ${(y0 + y1) / 2})` }, svg, 'Mean VUS-PR');
        groups.forEach((g, i) => {
            const n = g.bars.length, bw = Math.min(64, gw * 0.78 / n), left = x0 + i * gw + (gw - n * bw) / 2;
            g.bars.forEach((b, j) => {
                const x = left + j * bw;
                const r = el('rect', { x: x + 1.5, y: Y(b.v), width: bw - 3, height: y1 - Y(b.v), fill: b.color, rx: 2 }, svg);
                hover(r, `<b>${g.label}</b><br>${b.name}: ${b.v.toFixed(3)}` + (b.lo !== undefined ? `<br>95% interval ${b.lo.toFixed(3)} to ${b.hi.toFixed(3)}` : ''));
                if (b.lo !== undefined) el('line', { x1: x + bw / 2, y1: Y(b.lo), x2: x + bw / 2, y2: Y(b.hi), stroke: C.ink, 'stroke-width': 1.3, 'pointer-events': 'none' }, svg);
                const cx = x + bw / 2 + 5;
                el('text', { x: cx, y: y1 - 7, 'font-size': 13.5, fill: b.dark ? C.ink : '#fff', transform: `rotate(-90 ${cx} ${y1 - 7})`, 'pointer-events': 'none' }, svg, b.name);
            });
            if (g.dash !== undefined) el('line', { x1: left - 5, y1: Y(g.dash), x2: left + n * bw + 5, y2: Y(g.dash), stroke: C.ink, 'stroke-width': 1.8, 'stroke-dasharray': '5 4', 'pointer-events': 'none' }, svg);
            el('text', { x: x0 + (i + 0.5) * gw, y: H - 10, 'font-size': 15.5, 'text-anchor': 'middle', fill: C.ink }, svg, g.label);
        });
        el('line', { x1: x0, y1: y1, x2: x1, y2: y1, stroke: C.ink3 }, svg);
    }
    bars(document.getElementById('bars-a'), D.tracks.map(t => ({ label: t.track, bars: [
        { v: t.best_other_value, color: C.base, name: t.best_other },
        { v: t.icad, lo: t.icad_lo, hi: t.icad_hi, color: C.ours, name: 'ICAD' }] })), 760, 300);
    bars(document.getElementById('bars-b'), D.separate_prefix.map(t => ({ label: t.track, dash: t.constant, bars: [
        { v: t.best_other_value, color: C.base, name: t.best_other },
        { v: t.icad, color: C.ours, name: 'ICAD' },
        { v: t.icad_j, lo: t.icad_j_lo, hi: t.icad_j_hi, color: C.variant, name: 'ICAD-J', dark: true }] })), 480, 300);

    // ---- nav: show after the hero, mark the section in view ----
    const nav = document.getElementById('topnav'), links = [...document.querySelectorAll('.topnav-links a')];
    const sections = links.map(a => document.querySelector(a.getAttribute('href')));
    function onScroll() {
        nav.classList.toggle('visible', scrollY > 420);
        let k = -1;
        sections.forEach((s, i) => { if (s.getBoundingClientRect().top < 140) k = i; });
        links.forEach((a, i) => a.classList.toggle('active', i === k));
    }
    addEventListener('scroll', onScroll, { passive: true });
    onScroll();

    // ---- copy buttons, figure lightbox ----
    document.querySelectorAll('.code-copy').forEach(b => b.addEventListener('click', () => {
        navigator.clipboard.writeText(document.getElementById(b.dataset.target).textContent).then(() => {
            b.textContent = 'Copied'; setTimeout(() => { b.textContent = 'Copy'; }, 1500);
        });
    }));
    document.querySelectorAll('.gallery-grid img, .figure-wide img').forEach(img => img.addEventListener('click', () => {
        const box = document.createElement('div');
        box.className = 'lightbox';
        box.appendChild(Object.assign(document.createElement('img'), { src: img.src, alt: img.alt }));
        box.addEventListener('click', () => box.remove());
        document.body.appendChild(box);
    }));
})();
