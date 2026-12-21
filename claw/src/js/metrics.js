/* ============================================
   🦞 CLAW INTELLIGENCE — METRICS MODULE
   Dashboard metric computations + animated rollup
   ============================================ */

import { parseStars } from './filters.js';

const metricTotal = document.getElementById('totalCount');
const metricVerified = document.getElementById('verifiedCount');
const metricLang = document.getElementById('langCount');
const metricCategories = document.getElementById('categoryCount');
const metricStars = document.getElementById('totalStars');

/* ── Animated Counter ── */
function animateValue(el, target, duration = 1200, suffix = '') {
    if (!el) return;
    const start = 0;
    const startTime = performance.now();

    function update(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);
        // Ease-out cubic
        const ease = 1 - Math.pow(1 - progress, 3);
        const current = Math.round(start + (target - ease < 1 ? target * ease : target * ease));

        if (suffix) {
            if (target >= 1000000) {
                el.textContent = (current / 1000000).toFixed(1) + 'M';
            } else if (target >= 1000) {
                el.textContent = (current / 1000).toFixed(0) + 'k';
            } else {
                el.textContent = current + suffix;
            }
        } else {
            el.textContent = current;
        }

        if (progress < 1) {
            requestAnimationFrame(update);
        } else {
            // Ensure final value is exact
            if (suffix) {
                if (target >= 1000000) {
                    el.textContent = (target / 1000000).toFixed(1) + 'M';
                } else if (target >= 1000) {
                    el.textContent = (target / 1000).toFixed(0) + 'k';
                } else {
                    el.textContent = target + suffix;
                }
            } else {
                el.textContent = target;
            }
        }
    }

    requestAnimationFrame(update);
}

export function updateMetrics(data) {
    const total = data.length;
    animateValue(metricTotal, total);

    const verified = data.filter(d => d.forks !== undefined && d.forks !== null).length;
    animateValue(metricVerified, verified);

    const langs = new Set(data.map(a => a.language).filter(l => l && l !== 'Unknown' && l !== 'Various'));
    animateValue(metricLang, langs.size);

    const cats = new Set(data.map(a => a.category));
    animateValue(metricCategories, cats.size);

    const totalStars = data.reduce((sum, d) => sum + parseStars(d.stars), 0);
    animateValue(metricStars, totalStars, 1500, 'stars');
}
