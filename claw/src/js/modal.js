/* ============================================
   🦞 CLAW INTELLIGENCE — MODAL MODULE
   Card detail modal view
   ============================================ */

import { formatStars, parseStars } from './filters.js';
import { CATEGORY_COLORS, DEFAULT_COLOR } from './app.js';

const overlay = document.getElementById('modalOverlay');

/* ── XSS-safe text escaping ── */
function escapeHtml(str) {
    if (!str) return '';
    return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

/* ── One-time delegation setup (prevents listener leak) ── */
if (overlay) {
    overlay.addEventListener('click', (e) => {
        if (e.target === overlay || e.target.closest('.modal-close')) {
            closeModal();
        }
    });
}

export function openModal(agent) {
    if (!overlay) return;

    const noRepo = !agent.repo || agent.repo === 'Unknown';
    const repoUrl = noRepo ? null : 'https://' + agent.repo;
    const repoDisplay = noRepo ? 'No public repo' : agent.repo.replace('github.com/', '');
    const colors = CATEGORY_COLORS[agent.category] || DEFAULT_COLOR;
    const starNum = parseStars(agent.stars);
    const safeDesc = escapeHtml(agent.description) || 'No description available.';
    const safeName = escapeHtml(agent.name);

    const lastUpdated = agent.last_updated
        ? new Date(agent.last_updated).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })
        : '—';

    overlay.querySelector('.modal-content').innerHTML = `
        <button class="modal-close" aria-label="Close modal">&times;</button>
        <h2 class="modal-name">${safeName}</h2>
        ${noRepo
            ? `<span class="modal-repo" style="color:var(--text-tertiary); cursor:default">${repoDisplay}</span>`
            : `<a href="${repoUrl}" target="_blank" rel="noopener" class="modal-repo">${repoDisplay} ↗</a>`}
        <span class="badge" style="background:${colors.bg}; border:1px solid ${colors.border}; color:${colors.text}; margin-left: var(--space-3); vertical-align: middle">${escapeHtml(agent.category)}</span>

        <p class="modal-description">${safeDesc}</p>

        <div class="modal-meta-grid">
            <div class="modal-meta-item">
                <span class="modal-meta-value">${formatStars(agent.stars).replace('⭐ ', '') || '—'}</span>
                <span class="modal-meta-label">Stars</span>
            </div>
            <div class="modal-meta-item">
                <span class="modal-meta-value">${agent.forks != null ? agent.forks.toLocaleString() : '—'}</span>
                <span class="modal-meta-label">Forks</span>
            </div>
            <div class="modal-meta-item">
                <span class="modal-meta-value">${agent.open_issues != null ? agent.open_issues.toLocaleString() : '—'}</span>
                <span class="modal-meta-label">Issues</span>
            </div>
            <div class="modal-meta-item">
                <span class="modal-meta-value">${escapeHtml(agent.language) || 'Unknown'}</span>
                <span class="modal-meta-label">Language</span>
            </div>
            <div class="modal-meta-item">
                <span class="modal-meta-value">${escapeHtml(agent.license) || '—'}</span>
                <span class="modal-meta-label">License</span>
            </div>
            <div class="modal-meta-item">
                <span class="modal-meta-value">${lastUpdated}</span>
                <span class="modal-meta-label">Last Updated</span>
            </div>
        </div>

        ${agent.archived ? '<p style="color: #f87171; font-size: 0.85rem; font-weight: 600; margin-bottom: var(--space-4);">⚠️ This repository is archived</p>' : ''}

        ${noRepo ? '' : `<a href="${repoUrl}" target="_blank" rel="noopener" class="modal-cta">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"/></svg>
            View on GitHub
        </a>`}
    `;

    overlay.classList.add('active');
    document.body.style.overflow = 'hidden';

    // Focus close button for keyboard accessibility
    const closeBtn = overlay.querySelector('.modal-close');
    if (closeBtn) closeBtn.focus();
}

export function closeModal() {
    if (!overlay) return;
    overlay.classList.remove('active');
    document.body.style.overflow = '';
}
