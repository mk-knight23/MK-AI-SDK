/* ============================================
   🦞 CLAW INTELLIGENCE — FILTERS MODULE
   Search, category, language, sort
   ============================================ */

/* ── Star Parsing ── */
export function parseStars(s) {
    if (!s || s === 'Unknown') return 0;
    s = String(s).replace(/,/g, '').trim();
    if (s.endsWith('k')) return parseFloat(s) * 1000;
    return parseFloat(s) || 0;
}

export function formatStars(s) {
    const v = parseStars(s);
    if (v === 0) return '—';
    if (v >= 1000) return `⭐ ${(v / 1000).toFixed(1)}k`;
    return `⭐ ${v}`;
}

/* ── Setup Filters ── */
export function setupFilters(data) {
    const categoryFilter = document.getElementById('categoryFilter');
    const languageFilter = document.getElementById('languageFilter');

    // Category
    const cats = [...new Set(data.map(a => a.category))].sort();
    cats.forEach(c => {
        const count = data.filter(a => a.category === c).length;
        const opt = document.createElement('option');
        opt.value = c;
        opt.textContent = `${c} (${count})`;
        categoryFilter.appendChild(opt);
    });

    // Language
    const langs = [...new Set(data.map(a => a.language).filter(l => l && l !== 'Unknown' && l !== 'Various'))].sort();
    langs.forEach(l => {
        const count = data.filter(a => a.language === l).length;
        const opt = document.createElement('option');
        opt.value = l;
        opt.textContent = `${l} (${count})`;
        languageFilter.appendChild(opt);
    });
}

/* ── Filter + Sort ── */
export function filterData(agents) {
    const term = document.getElementById('searchInput').value.toLowerCase();
    const cat = document.getElementById('categoryFilter').value;
    const lang = document.getElementById('languageFilter').value;
    const sort = document.getElementById('sortFilter').value;

    let filtered = agents.filter(a => {
        const matchTerm = !term ||
            a.name.toLowerCase().includes(term) ||
            (a.language || '').toLowerCase().includes(term) ||
            (a.description || '').toLowerCase().includes(term) ||
            (a.category || '').toLowerCase().includes(term) ||
            (a.repo || '').toLowerCase().includes(term);
        const matchCat = cat === 'all' || a.category === cat;
        const matchLang = lang === 'all' || a.language === lang;
        return matchTerm && matchCat && matchLang;
    });

    if (sort === 'stars') {
        filtered.sort((a, b) => parseStars(b.stars) - parseStars(a.stars));
    } else if (sort === 'recent') {
        filtered.sort((a, b) => {
            const dateA = a.last_updated ? new Date(a.last_updated).getTime() : 0;
            const dateB = b.last_updated ? new Date(b.last_updated).getTime() : 0;
            return dateB - dateA;
        });
    } else if (sort === 'forks') {
        filtered.sort((a, b) => (b.forks || 0) - (a.forks || 0));
    } else if (sort === 'name') {
        filtered.sort((a, b) => a.name.localeCompare(b.name));
    } else if (sort === 'category') {
        filtered.sort((a, b) => a.category.localeCompare(b.category) || a.name.localeCompare(b.name));
    }

    return filtered;
}
