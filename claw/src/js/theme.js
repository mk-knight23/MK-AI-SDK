/* ============================================
   🦞 CLAW INTELLIGENCE — THEME MODULE
   Dark/light toggle with localStorage
   ============================================ */

export function setupTheme() {
    const toggle = document.getElementById('themeToggle');
    const icon = document.getElementById('themeIcon');
    const saved = localStorage.getItem('claw-theme') || 'dark';
    document.documentElement.setAttribute('data-theme', saved);
    icon.textContent = saved === 'dark' ? '🌙' : '☀️';

    toggle.addEventListener('click', () => {
        const current = document.documentElement.getAttribute('data-theme');
        const next = current === 'dark' ? 'light' : 'dark';
        document.documentElement.setAttribute('data-theme', next);
        localStorage.setItem('claw-theme', next);
        icon.textContent = next === 'dark' ? '🌙' : '☀️';
    });
}
