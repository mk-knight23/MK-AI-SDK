/* ============================================
   🦞 CLAW INTELLIGENCE — KEYBOARD MODULE
   Keyboard shortcuts + help overlay
   ============================================ */

import { closeModal } from './modal.js';

export function setupKeyboard(onFilter) {
    const helpOverlay = document.getElementById('keyboardHelp');

    document.addEventListener('keydown', (e) => {
        // Don't capture when typing in inputs
        const tag = e.target.tagName;
        const isInput = tag === 'INPUT' || tag === 'SELECT' || tag === 'TEXTAREA';

        if (e.key === 'Escape') {
            // Close modal first, then help, then clear search
            const modal = document.getElementById('modalOverlay');
            if (modal && modal.classList.contains('active')) {
                closeModal();
                return;
            }
            if (helpOverlay && helpOverlay.classList.contains('active')) {
                helpOverlay.classList.remove('active');
                return;
            }
            // Clear search
            const search = document.getElementById('searchInput');
            if (search.value) {
                search.value = '';
                onFilter();
            }
            return;
        }

        if (isInput) return;

        switch (e.key) {
            case '/':
                e.preventDefault();
                document.getElementById('searchInput').focus();
                break;
            case '?':
                e.preventDefault();
                if (helpOverlay) helpOverlay.classList.toggle('active');
                break;
            case 't':
                document.getElementById('themeToggle').click();
                break;
        }
    });

    // Close help on click
    if (helpOverlay) {
        helpOverlay.addEventListener('click', (e) => {
            if (e.target === helpOverlay) {
                helpOverlay.classList.remove('active');
            }
        });
    }
}
