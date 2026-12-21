/* ============================================
   🦞 CLAW INTELLIGENCE — RENDERER MODULE
   Virtual scroll card rendering
   With "New", "Stale", comparison mode, XSS-safe
   ============================================ */

import { formatStars, parseStars } from './filters.js';
import { CATEGORY_COLORS, DEFAULT_COLOR } from './app.js';
import { openModal } from './modal.js';

const BATCH_SIZE = 36;
let currentData = [];
let renderedCount = 0;
let observer = null;

const grid = document.getElementById('agentGrid');

/* ── XSS-safe text escaping ── */
function escapeHtml(str) {
    if (!str) return '';
    return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

/* ── Comparison State ── */
let compareMode = false;
let selectedForCompare = new Set();
let compareBar = null;

function initCompareBar() {
    if (compareBar) return;
    compareBar = document.createElement('div');
    compareBar.className = 'compare-bar';
    compareBar.id = 'compareBar';
    compareBar.innerHTML = `
        <div class="compare-bar-info"><strong id="compareCount">0</strong> selected for comparison</div>
        <div class="compare-bar-actions">
            <button class="btn-compare-cancel" id="compareClear">Clear</button>
            <button class="btn-compare" id="compareGo">Compare →</button>
        </div>
    `;
    document.body.appendChild(compareBar);

    compareBar.querySelector('#compareClear').addEventListener('click', clearCompare);
    compareBar.querySelector('#compareGo').addEventListener('click', showComparison);
}

function toggleCompare(agent, card) {
    const key = agent.name;
    if (selectedForCompare.has(key)) {
        selectedForCompare.delete(key);
        card.classList.remove('selected-for-compare');
    } else {
        if (selectedForCompare.size >= 4) return; // Max 4
        selectedForCompare.set(key, agent);
        card.classList.add('selected-for-compare');
    }
    updateCompareBar();
}

// Use Map for comparison to store agent refs
function initCompareState() {
    selectedForCompare = new Map();
}
initCompareState();

function updateCompareBar() {
    initCompareBar();
    const count = selectedForCompare.size;
    compareBar.querySelector('#compareCount').textContent = count;
    compareBar.classList.toggle('visible', count > 0);
}

function clearCompare() {
    selectedForCompare.clear();
    document.querySelectorAll('.selected-for-compare').forEach(c => c.classList.remove('selected-for-compare'));
    updateCompareBar();
}

function showComparison() {
    if (selectedForCompare.size < 2) return;
    const agents = [...selectedForCompare.values()];
    const overlay = document.getElementById('modalOverlay');
    if (!overlay) return;

    const stars = agents.map(a => parseStars(a.stars));
    const maxStars = Math.max(...stars);
    const forks = agents.map(a => a.forks || 0);
    const maxForks = Math.max(...forks);

    const headers = agents.map(a => `<th>${escapeHtml(a.name)}</th>`).join('');
    const rows = [
        ['Category', agents.map(a => escapeHtml(a.category))],
        ['Language', agents.map(a => escapeHtml(a.language) || 'Unknown')],
        ['Stars', agents.map((a, i) => {
            const v = parseStars(a.stars);
            return `<span class="${v === maxStars ? 'compare-best' : ''}">${formatStars(a.stars)}</span>`;
        })],
        ['Forks', agents.map((a, i) => {
            const v = a.forks || 0;
            return `<span class="${v === maxForks ? 'compare-best' : ''}">${v.toLocaleString()}</span>`;
        })],
        ['Open Issues', agents.map(a => a.open_issues != null ? a.open_issues.toLocaleString() : '—')],
        ['License', agents.map(a => escapeHtml(a.license) || '—')],
        ['Last Updated', agents.map(a => a.last_updated ? new Date(a.last_updated).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' }) : '—')],
        ['Status', agents.map(a => a.archived ? '📦 Archived' : '✅ Active')],
    ];

    const tableRows = rows.map(([label, vals]) =>
        `<tr><td>${label}</td>${vals.map(v => `<td>${v}</td>`).join('')}</tr>`
    ).join('');

    overlay.querySelector('.modal-content').innerHTML = `
        <button class="modal-close" aria-label="Close modal">&times;</button>
        <h2 class="modal-name">Compare ${agents.length} Projects</h2>
        <div style="overflow-x:auto; margin-top:var(--space-4)">
            <table class="compare-table">
                <thead><tr><th></th>${headers}</tr></thead>
                <tbody>${tableRows}</tbody>
            </table>
        </div>
    `;

    overlay.classList.add('active');
    document.body.style.overflow = 'hidden';
    clearCompare();
}

/* ── Staleness check (>6 months) ── */
function isStale(agent) {
    if (!agent.last_updated || agent.last_updated === 'Unknown') return false;
    const updated = new Date(agent.last_updated);
    const sixMonthsAgo = new Date();
    sixMonthsAgo.setMonth(sixMonthsAgo.getMonth() - 6);
    return updated < sixMonthsAgo;
}

/* ── "New" check (last 30 days based on last_updated) ── */
function isNew(agent) {
    if (!agent.last_updated || agent.last_updated === 'Unknown') return false;
    const updated = new Date(agent.last_updated);
    const thirtyDaysAgo = new Date();
    thirtyDaysAgo.setDate(thirtyDaysAgo.getDate() - 30);
    // Also check low star count — likely new project
    const starCount = parseStars(agent.stars);
    return updated > thirtyDaysAgo && starCount < 500;
}

export function renderAgents(data) {
    currentData = data;
    renderedCount = 0;
    grid.innerHTML = '';

    if (data.length === 0) {
        grid.innerHTML = '<div class="empty-state">No projects found matching your criteria.</div>';
        return;
    }

    renderBatch();
    setupScrollObserver();

    document.getElementById('resultsCount').textContent =
        `${data.length} project${data.length !== 1 ? 's' : ''}`;
}

function renderBatch() {
    const end = Math.min(renderedCount + BATCH_SIZE, currentData.length);

    for (let idx = renderedCount; idx < end; idx++) {
        const agent = currentData[idx];
        const card = createCard(agent, idx);
        grid.appendChild(card);
    }

    renderedCount = end;

    // Remove old sentinel, add new if more data
    const oldSentinel = grid.querySelector('.scroll-sentinel');
    if (oldSentinel) oldSentinel.remove();

    if (renderedCount < currentData.length) {
        const sentinel = document.createElement('div');
        sentinel.className = 'scroll-sentinel';
        sentinel.setAttribute('aria-hidden', 'true');
        grid.appendChild(sentinel);
    }
}

function setupScrollObserver() {
    if (observer) observer.disconnect();

    observer = new IntersectionObserver((entries) => {
        if (entries[0].isIntersecting && renderedCount < currentData.length) {
            renderBatch();
        }
    }, { rootMargin: '200px' });

    const sentinel = grid.querySelector('.scroll-sentinel');
    if (sentinel) observer.observe(sentinel);
}

function createCard(agent, idx) {
    const noRepo = !agent.repo || agent.repo === 'Unknown';
    const repoUrl = noRepo ? '#' : 'https://' + agent.repo;
    const repoDisplay = noRepo ? null : agent.repo.replace('github.com/', '');
    const colors = CATEGORY_COLORS[agent.category] || DEFAULT_COLOR;
    const starsDisplay = formatStars(agent.stars);
    const isArchived = agent.archived === true;
    const forks = agent.forks;
    const stale = isStale(agent);
    const isNewProject = isNew(agent);

    const card = document.createElement('article');
    card.className = 'agent-card';
    card.tabIndex = 0;
    card.setAttribute('role', 'button');
    card.setAttribute('aria-label', `View details for ${agent.name}`);
    card.style.animationDelay = `${Math.min(idx * 15, 500)}ms`;

    // Status badges
    let statusBadges = '';
    if (isArchived) statusBadges += '<span class="archived-tag">Archived</span>';
    if (stale && !isArchived) statusBadges += '<span class="stale-tag">Inactive</span>';
    if (isNewProject) statusBadges += '<span class="new-badge">New</span>';

    card.innerHTML = `
        <div class="compare-checkbox" title="Select for comparison">✓</div>
        <div class="card-header">
            <div>
                <h3 class="agent-name">${escapeHtml(agent.name)}</h3>
                ${noRepo
                    ? '<span class="repo-link" style="opacity:0.3">No public repo</span>'
                    : `<a href="${repoUrl}" target="_blank" rel="noopener" class="repo-link" onclick="event.stopPropagation()">${escapeHtml(repoDisplay)}</a>`}
            </div>
            <span class="badge" style="background:${colors.bg}; border:1px solid ${colors.border}; color:${colors.text}">${escapeHtml(agent.category)}</span>
        </div>

        <p class="description">${escapeHtml(agent.description) || 'No description available.'}</p>

        <div class="meta-info">
            <div class="meta-item">
                <svg class="meta-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/></svg>
                <span>${escapeHtml(agent.language) || 'Unknown'}</span>
            </div>
            <div class="meta-item">
                <span class="stars-value">${starsDisplay}</span>
            </div>
            <div class="meta-item">
                <svg class="meta-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>
                <span>${escapeHtml(agent.license) || '—'}</span>
            </div>
            ${forks != null ? `<div class="meta-item"><span>${forks} forks</span></div>` : ''}
            ${statusBadges}
        </div>
    `;

    // Card click → modal
    card.addEventListener('click', (e) => {
        if (e.target.closest('.compare-checkbox')) {
            e.stopPropagation();
            toggleCompare(agent, card);
            return;
        }
        openModal(agent);
    });

    card.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            openModal(agent);
        }
    });

    return card;
}
