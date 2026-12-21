/* ============================================
   🦞 CLAW INTELLIGENCE — CHARTS MODULE
   SVG donut chart + language bar chart
   Interactive hover, tooltips, click-to-filter
   ============================================ */

import { CATEGORY_COLORS, DEFAULT_COLOR } from './app.js';

/* ── Language Color Map ── */
const LANG_COLORS = {
    'TypeScript': '#3178c6', 'Python': '#3572a5', 'Rust': '#dea584',
    'Go': '#00add8', 'JavaScript': '#f1e05a', 'C': '#555555',
    'Java': '#b07219', 'Swift': '#f05138', 'Kotlin': '#a97bff',
    'C++': '#f34b7d', 'Dart': '#00b4ab', 'Zig': '#ec915c',
    'Ruby': '#701516', 'HTML': '#e34c26', 'Shell': '#89e051',
    'C#': '#178600', 'Crystal': '#000100', 'Common Lisp': '#3fb68b',
};

export function renderChart(data) {
    const container = document.getElementById('chartArea');
    if (!container) return;

    // Count by category
    const catCounts = {};
    data.forEach(a => {
        catCounts[a.category] = (catCounts[a.category] || 0) + 1;
    });

    const sorted = Object.entries(catCounts).sort((a, b) => b[1] - a[1]);
    const total = data.length;

    // SVG donut chart with interactive segments
    const size = 200;
    const cx = size / 2;
    const cy = size / 2;
    const outerR = 85;
    const innerR = 55;

    let startAngle = -90;
    const paths = [];

    sorted.forEach(([cat, count], idx) => {
        const fraction = count / total;
        const angle = fraction * 360;
        const endAngle = startAngle + angle;
        const colors = CATEGORY_COLORS[cat] || DEFAULT_COLOR;

        const startRad = (startAngle * Math.PI) / 180;
        const endRad = (endAngle * Math.PI) / 180;
        const largeArc = angle > 180 ? 1 : 0;

        const x1o = cx + outerR * Math.cos(startRad);
        const y1o = cy + outerR * Math.sin(startRad);
        const x2o = cx + outerR * Math.cos(endRad);
        const y2o = cy + outerR * Math.sin(endRad);

        const x1i = cx + innerR * Math.cos(endRad);
        const y1i = cy + innerR * Math.sin(endRad);
        const x2i = cx + innerR * Math.cos(startRad);
        const y2i = cy + innerR * Math.sin(startRad);

        const d = [
            `M ${x1o} ${y1o}`,
            `A ${outerR} ${outerR} 0 ${largeArc} 1 ${x2o} ${y2o}`,
            `L ${x1i} ${y1i}`,
            `A ${innerR} ${innerR} 0 ${largeArc} 0 ${x2i} ${y2i}`,
            'Z'
        ].join(' ');

        paths.push(`<path d="${d}" fill="${colors.text}" opacity="0.7" stroke="var(--bg-primary)" stroke-width="1.5"
            data-category="${cat}" data-count="${count}" data-percent="${(fraction * 100).toFixed(1)}"
            style="cursor:pointer; transition: opacity 0.2s, transform 0.2s; transform-origin: ${cx}px ${cy}px">
        </path>`);

        startAngle = endAngle;
    });

    const svg = `
        <svg viewBox="0 0 ${size} ${size}" width="${size}" height="${size}" role="img" aria-label="Category distribution chart" class="donut-svg">
            ${paths.join('\n')}
            <text x="${cx}" y="${cy - 6}" text-anchor="middle" fill="var(--text-primary)" font-size="24" font-weight="800" font-family="var(--font-primary)">${total}</text>
            <text x="${cx}" y="${cy + 14}" text-anchor="middle" fill="var(--text-tertiary)" font-size="10" font-weight="600" font-family="var(--font-primary)">PROJECTS</text>
        </svg>
        <div class="chart-tooltip" id="chartTooltip"></div>
    `;

    // Legend
    const legendItems = sorted.map(([cat, count]) => {
        const colors = CATEGORY_COLORS[cat] || DEFAULT_COLOR;
        return `<div class="legend-item" data-category="${cat}">
            <span class="legend-dot" style="background:${colors.text}"></span>
            <span>${cat}</span>
            <span class="legend-count">${count}</span>
        </div>`;
    }).join('');

    // Language distribution bar chart
    const langCounts = {};
    data.forEach(a => {
        const lang = a.language;
        if (lang && lang !== 'Unknown' && lang !== 'Various') {
            langCounts[lang] = (langCounts[lang] || 0) + 1;
        }
    });
    const langSorted = Object.entries(langCounts).sort((a, b) => b[1] - a[1]);
    const topLangs = langSorted.slice(0, 12);
    const maxLangCount = topLangs.length > 0 ? topLangs[0][1] : 1;

    const langBars = topLangs.map(([lang, count]) => {
        const pct = (count / maxLangCount * 100).toFixed(1);
        const color = LANG_COLORS[lang] || 'var(--accent-1)';
        return `<div class="lang-bar-row">
            <span class="lang-bar-label">${lang}</span>
            <div class="lang-bar-track">
                <div class="lang-bar-fill" style="width:${pct}%; background:${color}; opacity:0.8"></div>
            </div>
            <span class="lang-bar-count">${count}</span>
        </div>`;
    }).join('');

    container.innerHTML = `
        <h3 class="chart-title">Category Distribution</h3>
        <div class="chart-container" style="position:relative">
            ${svg}
            <div class="chart-legend">${legendItems}</div>
        </div>
        <h3 class="chart-title" style="margin-top:var(--space-6)">Language Distribution</h3>
        <div class="chart-container">
            <div class="lang-bar-container">${langBars}</div>
        </div>
    `;

    // ── Interactive donut: hover effects + tooltip ──
    const svgEl = container.querySelector('.donut-svg');
    const tooltip = container.querySelector('#chartTooltip');
    const allPaths = svgEl.querySelectorAll('path');

    allPaths.forEach(path => {
        path.addEventListener('mouseenter', (e) => {
            // Dim others
            allPaths.forEach(p => { p.style.opacity = p === path ? '1' : '0.3'; });
            // Scale up hovered
            path.style.transform = `scale(1.06)`;
            // Show tooltip
            const cat = path.dataset.category;
            const count = path.dataset.count;
            const pct = path.dataset.percent;
            tooltip.textContent = `${cat}: ${count} projects (${pct}%)`;
            tooltip.classList.add('visible');
        });

        path.addEventListener('mousemove', (e) => {
            const rect = container.querySelector('.chart-container').getBoundingClientRect();
            tooltip.style.left = `${e.clientX - rect.left + 12}px`;
            tooltip.style.top = `${e.clientY - rect.top - 30}px`;
        });

        path.addEventListener('mouseleave', () => {
            allPaths.forEach(p => { p.style.opacity = '0.7'; p.style.transform = ''; });
            tooltip.classList.remove('visible');
        });

        path.addEventListener('click', () => {
            const cat = path.dataset.category;
            const catFilter = document.getElementById('categoryFilter');
            catFilter.value = cat;
            catFilter.dispatchEvent(new Event('change'));
        });
    });

    // Click legend item → filter
    container.querySelectorAll('.legend-item').forEach(item => {
        item.addEventListener('click', () => {
            const cat = item.getAttribute('data-category');
            const catFilter = document.getElementById('categoryFilter');
            catFilter.value = cat;
            catFilter.dispatchEvent(new Event('change'));
        });
    });

    // Animate language bars on load
    requestAnimationFrame(() => {
        container.querySelectorAll('.lang-bar-fill').forEach(bar => {
            const targetWidth = bar.style.width;
            bar.style.width = '0%';
            requestAnimationFrame(() => {
                bar.style.width = targetWidth;
            });
        });
    });
}
