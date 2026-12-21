/* ============================================
   🦞 CLAW INTELLIGENCE — APPLICATION v5.0
   Main orchestrator — imports all modules
   ============================================ */

import { setupTheme } from './theme.js';
import { setupFilters, filterData } from './filters.js';
import { updateMetrics } from './metrics.js';
import { renderAgents } from './renderer.js';
import { renderChart } from './charts.js';
import { setupKeyboard } from './keyboard.js';
import { applyUrlState, syncUrlState } from './url-state.js';
import { setupExport } from './export.js';

/* ── Category Color System (17 categories) ── */
export const CATEGORY_COLORS = {
    'Core Variant':                 { bg: 'rgba(99,102,241,0.15)',  border: 'rgba(99,102,241,0.4)',  text: '#818cf8' },
    'Derivatives & Variants':      { bg: 'rgba(251,146,60,0.12)', border: 'rgba(251,146,60,0.35)', text: '#fb923c' },
    'Chinese Lobster Fever':       { bg: 'rgba(250,204,21,0.12)', border: 'rgba(250,204,21,0.35)', text: '#facc15' },
    'Security & Tools':            { bg: 'rgba(34,211,238,0.12)', border: 'rgba(34,211,238,0.35)', text: '#22d3ee' },
    'Infrastructure & Orchestration': { bg: 'rgba(168,85,247,0.12)', border: 'rgba(168,85,247,0.35)', text: '#a855f7' },
    'Awesome Lists':               { bg: 'rgba(34,197,94,0.12)',  border: 'rgba(34,197,94,0.35)',  text: '#22c55e' },
    'Experimental & Niche':        { bg: 'rgba(244,114,182,0.12)', border: 'rgba(244,114,182,0.35)', text: '#f472b6' },
    'Skills & Extensions':         { bg: 'rgba(96,165,250,0.12)', border: 'rgba(96,165,250,0.35)', text: '#60a5fa' },
    'Deployment & Ops':            { bg: 'rgba(248,113,113,0.12)', border: 'rgba(248,113,113,0.35)', text: '#f87171' },
    'Research & Academic':         { bg: 'rgba(167,139,250,0.12)', border: 'rgba(167,139,250,0.35)', text: '#a78bfa' },
    'Automation':                  { bg: 'rgba(74,222,128,0.12)', border: 'rgba(74,222,128,0.35)', text: '#4ade80' },
    'Coding & Dev Tools':          { bg: 'rgba(56,189,248,0.12)', border: 'rgba(56,189,248,0.35)', text: '#38bdf8' },
    'Channels & Integrations':     { bg: 'rgba(253,186,116,0.12)', border: 'rgba(253,186,116,0.35)', text: '#fdba74' },
    'Agent Company':               { bg: 'rgba(251,113,133,0.12)', border: 'rgba(251,113,133,0.35)', text: '#fb7185' },
    'Content & Creator':           { bg: 'rgba(192,132,252,0.12)', border: 'rgba(192,132,252,0.35)', text: '#c084fc' },
    'Business & Prediction':       { bg: 'rgba(163,230,53,0.12)', border: 'rgba(163,230,53,0.35)', text: '#a3e635' },
    'Agent Community':             { bg: 'rgba(45,212,191,0.12)', border: 'rgba(45,212,191,0.35)', text: '#2dd4bf' }
};

export const DEFAULT_COLOR = { bg: 'rgba(255,255,255,0.06)', border: 'rgba(255,255,255,0.12)', text: '#94a3b8' };

/* ── State ── */
let allAgents = [];
let filteredAgents = [];

function getFilteredData() {
    return filteredAgents;
}

/* ── Filter + Render ── */
function filterAndRender() {
    filteredAgents = filterData(allAgents);
    updateMetrics(filteredAgents);
    renderAgents(filteredAgents);
    syncUrlState();
}

/* ── Research Freshness Indicator ── */
async function loadResearchFreshness() {
    try {
        const resp = await fetch('data/research_log.json');
        const log = await resp.json();
        const timestamp = log.timestamp;
        if (!timestamp) return;

        const date = new Date(timestamp);
        const now = new Date();
        const diffMs = now - date;
        const diffHrs = Math.floor(diffMs / (1000 * 60 * 60));
        const diffDays = Math.floor(diffMs / (1000 * 60 * 60 * 24));

        let timeAgo;
        if (diffHrs < 1) timeAgo = 'less than an hour ago';
        else if (diffHrs < 24) timeAgo = `${diffHrs}h ago`;
        else if (diffDays === 1) timeAgo = 'yesterday';
        else timeAgo = `${diffDays} days ago`;

        const badge = document.querySelector('.freshness-badge span:last-child');
        if (badge) {
            badge.textContent = `Data refreshed ${timeAgo} · ${log.summary?.updated || 0} repos updated`;
        }
    } catch {
        // Silently fail — badge stays with static text
    }
}

/* ── Back to Top Button ── */
function setupBackToTop() {
    const btn = document.createElement('button');
    btn.className = 'back-to-top';
    btn.id = 'backToTop';
    btn.setAttribute('aria-label', 'Back to top');
    btn.innerHTML = `<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="18 15 12 9 6 15"/></svg>`;
    document.body.appendChild(btn);

    let visible = false;
    window.addEventListener('scroll', () => {
        const shouldShow = window.scrollY > 600;
        if (shouldShow !== visible) {
            visible = shouldShow;
            btn.classList.toggle('visible', visible);
        }
    }, { passive: true });

    btn.addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });
}

/* ── Initialization ── */
async function init() {
    try {
        const resp = await fetch('data/all_claws.json');
        if (!resp.ok) throw new Error(`HTTP ${resp.status}: ${resp.statusText}`);
        allAgents = await resp.json();

        // Setup everything
        setupFilters(allAgents);
        applyUrlState();
        setupTheme();
        setupKeyboard(filterAndRender);
        setupExport(getFilteredData);
        setupBackToTop();

        // Render chart with full dataset
        renderChart(allAgents);

        // Load research freshness (non-blocking)
        loadResearchFreshness();

        // Initial render
        filterAndRender();

        // Wire event listeners
        document.getElementById('searchInput').addEventListener('input', filterAndRender);
        document.getElementById('categoryFilter').addEventListener('change', filterAndRender);
        document.getElementById('languageFilter').addEventListener('change', filterAndRender);
        document.getElementById('sortFilter').addEventListener('change', filterAndRender);

        // Update hero count
        document.getElementById('heroCount').textContent = allAgents.length + '+';

    } catch (e) {
        console.error('Data load failed:', e);
        document.getElementById('agentGrid').innerHTML =
            '<div class="empty-state">Error loading data. Serve via HTTP: <code>python3 -m http.server 8000</code></div>';
    }
}

// ── Boot ──
init();
