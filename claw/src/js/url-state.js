/* ============================================
   🦞 CLAW INTELLIGENCE — URL STATE MODULE
   Persist filters in URL query params
   ============================================ */

export function readUrlState() {
    const params = new URLSearchParams(window.location.search);
    return {
        q: params.get('q') || '',
        cat: params.get('cat') || 'all',
        lang: params.get('lang') || 'all',
        sort: params.get('sort') || 'stars'
    };
}

export function applyUrlState() {
    const state = readUrlState();
    const search = document.getElementById('searchInput');
    const catFilter = document.getElementById('categoryFilter');
    const langFilter = document.getElementById('languageFilter');
    const sortFilter = document.getElementById('sortFilter');

    if (state.q) search.value = state.q;
    if (state.cat !== 'all') catFilter.value = state.cat;
    if (state.lang !== 'all') langFilter.value = state.lang;
    if (state.sort !== 'stars') sortFilter.value = state.sort;
}

export function syncUrlState() {
    const search = document.getElementById('searchInput').value;
    const cat = document.getElementById('categoryFilter').value;
    const lang = document.getElementById('languageFilter').value;
    const sort = document.getElementById('sortFilter').value;

    const params = new URLSearchParams();
    if (search) params.set('q', search);
    if (cat !== 'all') params.set('cat', cat);
    if (lang !== 'all') params.set('lang', lang);
    if (sort !== 'stars') params.set('sort', sort);

    const qs = params.toString();
    const newUrl = qs ? `${window.location.pathname}?${qs}` : window.location.pathname;
    window.history.replaceState(null, '', newUrl);
}
