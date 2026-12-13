// One comparison, drawn into an SVG with viewBox 0 0 888 372: reference and query on top, the model's anomaly
// probability under the query, two readouts under the reference. Used by the page widget (script.js) and by the
// video (video/gif.html), so both show the same picture of the same model outputs (assets/data.js).
(function () {
    const NS = 'http://www.w3.org/2000/svg';
    const C = { ours: '#2b6cb0', oursBg: '#e8f0fa', ref: '#8c95a3', ink: '#1a2230', ink2: '#475569', ink3: '#64748b', line: '#dbe2ea', tint: '#f6f8fb', bad: '#b5473a' };
    const W = 888, MID = 444, PY = 30, PH = 196, SY = 268, SH = 96;

    function el(tag, a, p, txt) {
        const e = document.createElementNS(NS, tag);
        for (const k in a) e.setAttribute(k, a[k]);
        if (txt !== undefined) e.textContent = txt;
        if (p) p.appendChild(e);
        return e;
    }
    const lerp = (a, b, t) => a + (b - a) * t;
    function poly(v, x, w, y, h, lo, hi) {
        let d = '';
        for (let i = 0; i < v.length; i++) d += (i ? 'L' : 'M') + (x + i * w / (v.length - 1)).toFixed(1) + ',' + (y + h - (v[i] - lo) / (hi - lo) * h).toFixed(1);
        return d;
    }

    // s: { ref, ref2, mix, refShow, refName, query, query2, qmix, queryShow, prob, reveal, label, labelShow }
    //   range: [lo, hi] of the value axis (default: of the traces given).
    //   ref2/mix and query2/qmix cross-fade to a second trace; reveal in [0, 1] sweeps the output from the left.
    function draw(svg, s) {
        svg.innerHTML = '';
        const defs = el('defs', {}, svg);
        el('rect', { x: MID, y: SY - 4, width: (W - MID) * s.reveal, height: SH + 8 }, el('clipPath', { id: 'cmp-reveal' }, defs));
        el('rect', { x: 1, y: PY, width: MID - 1, height: PH }, el('clipPath', { id: 'cmp-left' }, defs));

        // frame: reference half tinted, query half white
        el('rect', { x: 0.75, y: PY, width: W - 1.5, height: PH, rx: 10, fill: '#fff', stroke: C.line, 'stroke-width': 1.5 }, svg);
        el('path', { d: `M${MID},${PY + 0.75} H11 a10,10 0 0 0 -10,10 V${PY + PH - 10.75} a10,10 0 0 0 10,10 H${MID} Z`, fill: C.tint }, svg);
        el('line', { x1: MID, y1: PY + 1, x2: MID, y2: PY + PH - 1, stroke: C.ink3, 'stroke-width': 1.2, 'stroke-dasharray': '4 4' }, svg);
        el('text', { x: 4, y: 19, 'font-size': 16, 'font-weight': 700, fill: C.ink3 }, svg, 'Reference: normal data');
        el('text', { x: MID + 12, y: 19, 'font-size': 16, 'font-weight': 700, fill: C.ink }, svg, 'Query');

        // the labelled span, in the query and under the output
        const L = s.query.length, lab = [];
        s.label.forEach((v, i) => { if (v) lab.push(i); });
        if (lab.length && s.labelShow > 0) {
            const a = lab[0] / L, b = (lab[lab.length - 1] + 1) / L, hw = W - MID;
            for (const [y, h] of [[PY + 1, PH - 2], [SY, SH]])
                el('rect', { x: MID + a * hw, y, width: (b - a) * hw - 1, height: h, fill: C.bad, opacity: 0.14 * s.labelShow }, svg);
        }

        // traces share one vertical scale, in units of the reference's standard deviation
        const all = [s.ref, s.ref2, s.query, s.query2].filter(Boolean).flat();
        const [lo, hi] = s.range || [Math.min(...all), Math.max(...all)], ty = PY + 16, th = PH - 32;
        const refs = el('g', { 'clip-path': 'url(#cmp-left)' }, svg);
        const dx = -40 * (1 - s.refShow);
        for (const [v, o] of [[s.ref, (1 - (s.mix || 0)) * s.refShow], [s.ref2, (s.mix || 0) * s.refShow]])
            if (v && o > 0.01) el('path', { d: poly(v, 8 + dx, MID - 14, ty, th, lo, hi), fill: 'none', stroke: C.ref, 'stroke-width': 1.5, 'stroke-linejoin': 'round', opacity: o }, refs);
        if (s.refShow < 0.5) el('text', { x: MID / 2, y: PY + PH / 2 + 22, 'font-size': 66, 'font-weight': 700, 'text-anchor': 'middle', fill: C.line, opacity: 1 - 2 * s.refShow }, svg, '?');
        for (const [v, o] of [[s.query, (1 - (s.qmix || 0)) * s.queryShow], [s.query2, (s.qmix || 0) * s.queryShow]])
            if (v && o > 0.01) el('path', { d: poly(v, MID + 6, W - MID - 14, ty, th, lo, hi), fill: 'none', stroke: C.ink, 'stroke-width': 1.5, 'stroke-linejoin': 'round', opacity: o }, svg);

        // the output: one probability for each query point
        el('text', { x: MID, y: SY - 10, 'font-size': 15, 'font-weight': 700, fill: C.ours }, svg, 'Anomaly probability of each query point');
        el('rect', { x: MID, y: SY, width: W - MID - 0.75, height: SH, rx: 6, fill: 'none', stroke: C.line, 'stroke-width': 1.5 }, svg);
        el('text', { x: MID - 8, y: SY + 13, 'font-size': 13, 'text-anchor': 'end', fill: C.ink3 }, svg, '1');
        el('text', { x: MID - 8, y: SY + SH - 2, 'font-size': 13, 'text-anchor': 'end', fill: C.ink3 }, svg, '0');
        const g = el('g', { 'clip-path': 'url(#cmp-reveal)' }, svg);
        const d = poly(s.prob, MID + 2, W - MID - 5, SY + 8, SH - 12, 0, 1);
        el('path', { d: d + `L${W - 3},${SY + SH - 4} L${MID + 2},${SY + SH - 4} Z`, fill: C.ours, opacity: 0.22 }, g);
        el('path', { d, fill: 'none', stroke: C.ours, 'stroke-width': 2.6, 'stroke-linejoin': 'round' }, g);

        // readouts
        const mean = s.prob.reduce((a, b) => a + b, 0) / s.prob.length;
        const tiles = [['Reference', s.refShow > 0.5 ? s.refName : 'None', s.refShow > 0.5 && s.refAlert ? C.bad : C.ink, 17],
                       ['Mean probability', s.reveal > 0.02 ? mean.toFixed(2) : '–', C.ours, 30]];
        tiles.forEach(([label, value, col, size], i) => {
            const x = i * 208;
            el('rect', { x, y: SY, width: 196, height: SH, rx: 8, fill: C.tint }, svg);
            el('text', { x: x + 98, y: SY + 28, 'font-size': 12.5, 'text-anchor': 'middle', fill: C.ink2, 'letter-spacing': '0.05em' }, svg, label.toUpperCase());
            el('text', { x: x + 98, y: SY + (size > 20 ? 70 : 64), 'font-size': size, 'font-weight': 700, 'text-anchor': 'middle', fill: col }, svg, value);
        });
    }

    window.Compare = { draw, lerp, C };
})();
